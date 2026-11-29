# Evidence-first quality contract

LJ Signal Lab is intentionally small: every signal should be explainable, reproducible, and useful to someone making a business or technical decision.

## Input contract

A CSV workflow extract should have:

- a header row;
- stable column names;
- a documented date or status field when reporting trends;
- no hidden transformation between the input and the report.

## Signal contract

Each validation signal should state:

| Field | Purpose |
|---|---|
| `path` | Row, column, or response field involved |
| `rule` | Rule that was evaluated |
| `severity` | `info`, `warning`, or `error` |
| `message` | Human-readable explanation |

## Release checklist

- Run the Python unit tests.
- Check the sample output against the documented schema.
- Confirm a failure case is represented.
- Keep the result deterministic for the same input.
- Record any changed rule in the README or release notes.

This contract keeps the lab useful for data analysis, API validation, quality engineering, and workflow improvement without adding unnecessary dependencies.