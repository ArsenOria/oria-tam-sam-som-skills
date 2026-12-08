"""Calculate bottom-up TAM, SAM and modeled SOM from supplied annual inputs."""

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


def read_price(value):
    if type(value) not in (int, str, Decimal) or not re.fullmatch(r"[0-9]+(?:\.[0-9]{1,2})?", str(value)):
        raise ValueError("annual_contract_value must be a nonnegative amount with up to two decimals")
    major, _, minor = str(value).partition(".")
    return 100 * int(major) + int(minor.ljust(2, "0"))


def cohort(value, name):
    data = object_value(value, name)
    count = data.get("customers")
    if type(count) is not int or count < 0:
        raise ValueError(f"{name}.customers must be a nonnegative whole count")
    return count, line(data.get("scope"), f"{name}.scope"), line(data.get("source"), f"{name}.source")


def markdown(value):
    return "".join("\\" + character if character in r"\`*_{}[]<>#|" else character for character in value)


def annual_value(cents, currency):
    major, minor = divmod(cents, 100)
    return f"{currency} {major:,}.{minor:02d}"


def build_report(value):
    data = object_value(value, "market")
    market = line(data.get("market"), "market")
    unit = line(data.get("customer_unit"), "customer_unit")
    snapshot = read_date(data.get("count_as_of"), "count_as_of")
    horizon = read_date(data.get("som_by"), "som_by")
    if horizon < snapshot:
        raise ValueError("som_by must be on or after count_as_of")
    currency = line(data.get("currency"), "currency")
    if not re.fullmatch(r"[A-Z]{3}", currency):
        raise ValueError("currency must be a three-letter uppercase currency code")
    annual_price = read_price(data.get("annual_contract_value"))
    price_source = line(data.get("price_source"), "price_source")
    cohorts = {name: cohort(data.get(name.lower()), name.lower()) for name in ("TAM", "SAM", "SOM")}
    tam, sam, som = (cohorts[name][0] for name in ("TAM", "SAM", "SOM"))
    if not 0 <= som <= sam <= tam:
        raise ValueError("cohorts must satisfy 0 ≤ SOM ≤ SAM ≤ TAM")

    output = [
        f"# TAM, SAM, and SOM for {markdown(market)}",
        "",
        f"- **Count unit** — {markdown(unit)}",
        f"- **TAM/SAM snapshot** — {snapshot.isoformat()}",
        f"- **SOM endpoint** — {horizon.isoformat()}",
        f"- **Annual contract value per unit** — {annual_value(annual_price, currency)}. Source: {markdown(price_source)}.",
        "",
        "| Market | Units | Annualized opportunity | Scope | Source |",
        "| --- | ---: | ---: | --- | --- |",
    ]
    for name, (count, scope, source) in cohorts.items():
        opportunity = annual_value(count * annual_price, currency)
        output.append(f"| {name} | {count:,} | {opportunity} | {markdown(scope)} | {markdown(source)} |")
    output.extend([
        "",
        "Each opportunity is the supplied count multiplied by the same annual contract value.",
        "SOM is the annualized opportunity implied by reaching the stated endpoint count. "
        "Realized or cumulative revenue would require a separate timing and collections model.",
    ])
    return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Market inputs JSON")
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
