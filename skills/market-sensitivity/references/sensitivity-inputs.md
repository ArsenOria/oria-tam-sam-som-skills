# Sensitivity inputs

Use the same market, unit, dates, and currency as the baseline sizing report. Each scenario estimates annualized SOM as endpoint customers multiplied by annual contract value per unit. A row changes endpoint customers and a column changes price, holding the serviceable cohort and period fixed.

| Field | Value |
| --- | --- |
| `market`, `customer_unit`, and `currency` | One-line labels for the market, counted unit, and three-letter uppercase currency code. Supply the actual currency code for your inputs. |
| `count_as_of` and `som_by` | SAM snapshot date and modeled SOM endpoint, in `YYYY-MM-DD`. |
| `sam_customers` and `sam_source` | Nonnegative integer cap on all endpoint customer counts and its source or assumption locator. |
| `base_customers` and `base_annual_contract_value` | Baseline count and price. Both must occur on their respective axes. |
| `customer_options` | Array of objects with nonnegative integer `customers` values and `source` locators. Each count must be unique and at most SAM. |
| `price_options` | Array of objects with nonnegative `annual_contract_value` values of up to two decimals and `source` locators. Each value must be unique. |

The script sorts both axes, highlights the base case, and lists the source or assumption for each axis value. It uses exact integer arithmetic at two decimal places. Each run uses one supplied currency label and makes no currency-specific minor-unit adjustment or currency conversion. Keep source locators, the endpoint date, currency, and the denominator with any table or chart derived from the results.

Compare combinations with the sales and pricing assumptions that informed the two axes. The static grid cannot tell you whether an endpoint customer count is realistic at a given price. [Stripe on bottom-up sizing and capture estimates](https://stripe.com/resources/more/tam-sam-and-som)
