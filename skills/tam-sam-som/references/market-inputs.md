# Market inputs

Use a JSON object with these fields.

| Field | Value |
| --- | --- |
| `market` and `customer_unit` | Name the product market and the denominator, such as a site, organization, or seat. Use the same unit across all three cohorts. |
| `count_as_of` | Snapshot date for the TAM and SAM cohorts, in `YYYY-MM-DD`. |
| `som_by` | Date when the modeled SOM customer count would be reached, on or after the snapshot. |
| `currency` | Three uppercase letters, such as USD or EUR. Supply the actual code for the contract value. No currency lookup or conversion is performed. |
| `annual_contract_value` and `price_source` | Nonnegative price per unit per year with up to two decimals, plus a source or assumption locator. |
| `tam`, `sam`, and `som` | An object for each cohort with a nonnegative integer `customers`, a one-line `scope`, and a one-line `source` locator. |

TAM counts eligible units in the stated market. SAM narrows that cohort to units you can serve. SOM counts modeled paying units within SAM at the specified endpoint. Supply each count and describe the selection rules in its scope or source material. Review the cohort definitions to confirm the subsets are valid. The script checks the numerical order SOM ≤ SAM ≤ TAM.

The report multiplies each count by the same annual contract value. Values are computed with exact integer arithmetic at two decimal places. Each run uses one supplied currency label and makes no currency-specific minor-unit adjustment or currency conversion. Supply a separate model if price varies by segment or if you need to estimate realized revenue over time.

Use an explicit denominator when sourcing counts. For example, an establishment count can differ from a count of parent firms. [Stripe on bottom-up sizing](https://stripe.com/resources/more/tam-sam-and-som) · [U.S. Census Business Builder FAQ](https://www.census.gov/data/data-tools/cbb/help/faqs.html)
