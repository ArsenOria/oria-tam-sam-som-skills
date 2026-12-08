# Tests and installed Claude Code runs

From the repository root, run `python3 -m unittest discover -s tests -v` and `python3 .github/scripts/validate_repo.py`. The validator also runs each exact-output eval installed with the repository.

- [TAM, SAM, and SOM run](tam-sam-som/runs.md)
- [Market sensitivity run](market-sensitivity/runs.md)

The local suite uses only standard-library Python 3.9 or newer and synthetic data.
