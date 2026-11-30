# Shopify CSV Preflight

A local-first prototype for reviewing Shopify-style product CSVs before import.

## Browser demo

Open [index.html](index.html) in a modern browser, then choose or drop a CSV file. The browser demo processes the file locally; it does not upload it to a server.

## Try it and give feedback

- [Open the browser demo source](index.html)
- [Use the sample CSV](examples/sample_products.csv)
- [Leave feedback or report a bug](https://github.com/shreaaya/shopify-csv-preflight/issues/1)

Please test with synthetic or redacted data only. This prototype is not an official Shopify validator and does not guarantee that a CSV will import successfully.

## Python command-line tool

Requires Python 3.10 or newer. No third-party packages are required.

```bash
python shopify_preflight.py examples/sample_products.csv --output cleaned-copy.csv --report findings.json
```

The command prints a summary. It returns exit code `1` when required-field errors are found, `0` when no errors are found, and `2` when the input cannot be read.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Current checks

- Missing `Handle` or `Title` columns
- Blank handles and titles
- Duplicate variant SKUs
- Rows with a different number of fields from the header
- Empty files and malformed quoted CSV fields

Repeated `Handle` values are allowed because Shopify product CSVs commonly use the same handle across multiple variant rows.

## Exports

- A padded CSV copy. Original headers are retained, and extra row values are preserved under generated `Extra Column N` headers.
- A JSON findings report.

## Privacy

The browser demo does not upload files. The CLI reads and writes local files. Use sample or non-sensitive data when testing.

## Limitations

This is an early prototype, not an official Shopify validator. It does not implement every Shopify CSV/import rule, guarantee importer compatibility, or modify a live store. Review all findings and exported data before use.


## Project notes

- [Pilot scope and safe-use boundaries](PILOT_SCOPE.md)
- [Market validation notes](MARKET_VALIDATION.md)
- [Merchant feedback request draft](OUTREACH_DRAFT.md)

## Status

Experimental prototype. Checks are limited to the list above; comprehensive Shopify compatibility and willingness to pay have not been validated.
