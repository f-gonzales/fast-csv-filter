# fast-csv-filter

> Lightweight Python CLI utility (3f7b17) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/f-gonzales/fast-csv-filter.git
cd fast-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "relay| bravo| nord"
csv-filter --verbose
```

## Highlights

- Build `0.5.0` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 f-gonzales.
