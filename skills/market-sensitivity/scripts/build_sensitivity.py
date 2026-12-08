"""Build a two-axis sensitivity table for a modeled SOM endpoint."""

import argparse
from datetime import date
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re


def object_value(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"{name} must be an object")
    return value


def line(value, name):
    if not isinstance(value, str) or not value.strip() or len(value.strip().splitlines()) != 1:
        raise ValueError(f"{name} must be a nonempty single line")
    return value.strip()


def read_date(value, name):
    text = line(value, name)
    try:
        if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
            raise ValueError
        return date.fromisoformat(text)
    except ValueError:
        raise ValueError(f"{name} must be a calendar date in YYYY-MM-DD format") from None


def customers(value, name):
    if type(value) is not int or value < 0:
        raise ValueError(f"{name} must be a nonnegative whole count")
    return value


def price(value, name):
    if type(value) not in (int, str, Decimal) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", str(value)):
        raise ValueError(f"{name} must be a nonnegative amount with up to two decimals")
    major, _, minor = str(value).partition(".")
    return 100 * int(major) + int(minor.ljust(2, "0"))


def series(value, name, key, read_value):
    if not isinstance(value, list) or not value:
        raise ValueError(f"{name} must be a nonempty array")
    options = {}
    for entry in value:
        item = object_value(entry, f"{name} entry")
        option = read_value(item.get(key), f"{name}.{key}")
        if option in options:
            raise ValueError(f"{name} contains a duplicate value")
        options[option] = line(item.get("source"), f"{name}.source")
    return dict(sorted(options.items()))


def markdown(value):
    return "".join("\\" + character if character in r"\`*_{}[]<>#|" else character for character in value)


def annual_value(cents, currency):
    major, minor = divmod(cents, 100)
    return f"{currency} {major:,}.{minor:02d}"


def build_report(value):
    data = object_value(value, "sensitivity")
    market = line(data.get("market"), "market")
    unit = line(data.get("customer_unit"), "customer_unit")
    snapshot = read_date(data.get("count_as_of"), "count_as_of")
    horizon = read_date(data.get("som_by"), "som_by")
    if horizon < snapshot:
        raise ValueError("som_by must be on or after count_as_of")
    currency = line(data.get("currency"), "currency")
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency must be a three-letter uppercase currency code")
    sam = customers(data.get("sam_customers"), "sam_customers")
    sam_source = line(data.get("sam_source"), "sam_source")
    base_count = customers(data.get("base_customers"), "base_customers")
    base_price = price(data.get("base_annual_contract_value"), "base_annual_contract_value")
    counts = series(data.get("customer_options"), "customer_options", "customers", customers)
    prices = series(data.get("price_options"), "price_options", "annual_contract_value", price)
    if max(counts) > sam:
        raise ValueError("each customer option must be at most sam_customers")
    if base_count not in counts or base_price not in prices:
        raise ValueError("the base customer count and contract value must occur in their scenario axes")

    output = [
        f"# SOM sensitivity for {markdown(market)}",
        "",
        f"- **Count unit** — {markdown(unit)}",
        f"- **SAM cap as of {snapshot.isoformat()}** — {sam:,} units. Source: {markdown(sam_source)}.",
        f"- **SOM endpoint** — {horizon.isoformat()}",
        f"- **Base annualized SOM** — {annual_value(base_count * base_price, currency)} "
        f"from {base_count:,} units at {annual_value(base_price, currency)} per unit per year.",
        "",
        "Cells show annualized opportunity at the endpoint. Columns are annual contract values per unit.",
        "",
        "| Endpoint units | " + " | ".join(annual_value(value, currency) for value in prices) + " |",
        "| ---: | " + " | ".join("---:" for _ in prices) + " |",
    ]
    for count in counts:
        cells = []
        for annual_price in prices:
            result = annual_value(count * annual_price, currency)
            cells.append(f"**{result}**" if (count, annual_price) == (base_count, base_price) else result)
        output.append(f"| {count:,} | " + " | ".join(cells) + " |")
    output.extend(["", "## Input assumptions", ""])
    output.extend(f"- **{count:,} endpoint units** — {markdown(source)}." for count, source in counts.items())
    output.extend(
        f"- **{annual_value(value, currency)} per unit per year** — {markdown(source)}."
        for value, source in prices.items()
    )
    output.extend(["", "The grid varies only endpoint customer counts and annual prices. "
                        "A revenue forecast would also need timing, retention, and collections assumptions."])
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Sensitivity inputs JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        print(build_report(data))
    except InvalidOperation:
        parser.exit(2, "error: JSON contains a number outside the supported decimal range\n")
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
