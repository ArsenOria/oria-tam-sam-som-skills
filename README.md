<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - TAM SAM SOM Claude Skills</h1>

<p align="center">Calculate TAM, SAM, and SOM and build a sourced sensitivity table with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A Claude market-sizing result and an illustrative Oria slide showing 57.6 million dollars TAM, 14.4 million SAM, and 864 thousand SOM in a synthetic annualized example."></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Calculate TAM, SAM, and SOM from supplied annual inputs and source locators | ✅ | ✅ |
| Build an assumptions table and two-axis SOM sensitivity grid | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the open-source skills to review the inputs and calculate market opportunities. Use the separately installed Oria connector to preview a design and export an editable PowerPoint file. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Count the eligible, serviceable, and modeled paying cohorts, multiply by an annual value per customer, and recompute each sensitivity combination by hand.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The skills use local JSON and return Markdown. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two offline Claude skills help you prepare market-sizing estimates and assumption tables. Each ships a Python 3.9+ standard-library script, a synthetic example, and exact-output evals.

- [TAM, SAM, and SOM](skills/tam-sam-som/SKILL.md) multiplies the supplied counts by an annual value per customer unit and records the source, scope, and time basis.
- [Market sensitivity](skills/market-sensitivity/SKILL.md) varies endpoint customer counts and annual prices in a two-axis grid, records each assumption, and highlights the base case.

Use the estimates as annualized opportunities given your inputs. Review the customer denominator and cohort definitions before sharing a slide.

## Quick start

### Calculate TAM, SAM, and SOM and build a sensitivity grid

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 skills/tam-sam-som/scripts/size_market.py examples/market-inputs.json
python3 skills/market-sensitivity/scripts/build_sensitivity.py examples/sensitivity-inputs.json
```

With a base annual contract value of USD 4,800 per site, the example gives USD 57.6M TAM, USD 14.4M SAM, and USD 864,000 modeled SOM at the end of 2029. The sensitivity grid varies the endpoint counts and annual prices. [Sizing report](examples/market-sizing.md) · [Sensitivity grid](examples/som-sensitivity.md) · [Source notes](examples/synthetic-market-notes.md)

### Run the installed audit

After installing the plugin, open Claude Code with the [example inputs](examples/README.md) in the working folder.

> Use tam-sam-som on market-inputs.json. Run the bundled script and show its report.

> Use market-sensitivity on sensitivity-inputs.json. Run the bundled script and show its table.

Supply the underlying source notes when you want Claude to compare the inputs with their locators. [Installed Claude Code run records](tests/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-tam-sam-som@oria-tam-sam-som-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-tam-sam-som-skills
/plugin install oria-tam-sam-som@oria-tam-sam-som-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-tam-sam-som-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [TAM, SAM, and SOM](skills/tam-sam-som/SKILL.md) | Calculate bottom-up TAM, SAM, and SOM from these annual inputs. | A table of nested cohort counts, annualized values, scopes, and sources. |
| [Market sensitivity](skills/market-sensitivity/SKILL.md) | Build a SOM sensitivity table for these customer counts and annual prices. | A two-axis annualized SOM grid with the base case and input assumptions. |

## What to export

| Task | Report or file |
| --- | --- |
| Calculate bottom-up market size | [Market inputs JSON](examples/market-inputs.json) |
| Build a sensitivity grid for the market slide | [Sensitivity inputs JSON](examples/sensitivity-inputs.json) |

Prepare one denominator, a currency, a count snapshot date, and an endpoint date. Include source locators for counts and price, then document where scenario alternatives came from.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Run the Python scripts on the JSON you supply. They read the named input and print the report to stdout. Copy the reviewed figures and labels into your slide editor.

**Oria connector.** In Claude or ChatGPT, install the official Oria connector and give it the reviewed sizing and assumptions. Review the design before requesting editable PowerPoint export. To work within an existing deck, the PowerPoint desktop add-in can insert the redesign as a new editable slide after the original. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account. Check the plan and token balance before requesting designs. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share the relevant text from your reviewed sizing and assumptions. Check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the JSON input locally and make no network calls. The example market and its source notes are synthetic. Share material you are authorized to send when you use Oria's hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team, and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

The scripts check supplied numeric bounds and require source or assumption locators. Review the underlying data to confirm cohort membership, denominator, timing, and price applicability. The model uses whole customer counts, one supplied currency label, and exact two-decimal arithmetic with no currency-specific minor-unit adjustment or conversion. SOM is annualized potential implied by the specified endpoint count. A realized revenue estimate requires separate timings and collections assumptions.

The Oria PowerPoint web add-in inserts the selected design as a picture. Use a supported Microsoft 365 desktop version to work with editable elements in PowerPoint. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>What do TAM, SAM, and SOM mean?</summary>

TAM is the total addressable market. SAM narrows it to the customers the business can serve. SOM estimates the customer base you could capture within SAM by a stated endpoint. [Stripe market-sizing guide](https://stripe.com/resources/more/tam-sam-and-som)

</details>

<details>
<summary>How do I calculate bottom-up TAM, SAM, and SOM?</summary>

Count units at each of the three levels and multiply each count by the annual contract value per unit. Keep the denominator and date visible. A count of warehouse sites can differ from a count of the companies that operate them. [Stripe market-sizing guide](https://stripe.com/resources/more/tam-sam-and-som) · [U.S. Census Business Builder FAQ](https://www.census.gov/data/data-tools/cbb/help/faqs.html)

</details>

<details>
<summary>What does annualized SOM represent?</summary>

It is the modeled number of paying customers at a stated endpoint multiplied by the annual contract value per customer. In the example, 180 modeled sites at USD 4,800 per site imply USD 864,000 annualized SOM. Forecast realized revenue separately. [Synthetic market notes](examples/synthetic-market-notes.md)

</details>

<details>
<summary>How do I show sensitivity on a market-sizing slide?</summary>

Cross alternative endpoint customer counts with annual contract values, keeping SAM and the period fixed. Highlight the base case and show the source or assumption for each axis value. [Example table](examples/som-sensitivity.md)

</details>

<details>
<summary>Can I turn the reviewed market analysis into an editable PowerPoint slide?</summary>

Use the official Oria connector in Claude or ChatGPT to review the design and request editable PowerPoint export, or use the Oria add-in on supported PowerPoint desktop builds. In PowerPoint for the web, the add-in inserts the selected design as a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic market inputs or sensitivity file with the observed and expected result. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria Pitch Deck Claude Skills](https://github.com/ArsenOria/oria-pitch-deck-skills) — Place reviewed market figures in a sourced pitch outline and check draft claims.
- [Oria Claude Finance Skills](https://github.com/andreworia/claude-finance-skills) — Find related finance workflows for building and checking the material behind a deck.
- [Oria Consulting Slides Claude Skills](https://github.com/ArsenOria/oria-consulting-slides-skills) — Review the layout and headline after the market-sizing slide takes shape.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
