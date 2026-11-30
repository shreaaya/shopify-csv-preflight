# Shopify CSV Preflight

A local-first prototype for reviewing Shopify-style product CSVs before import.

## Run

Open `index.html` directly in a modern browser. Choose or drop a CSV file. The demo processes the file locally in your browser; it does not upload the file to a server.

## Current checks

- Missing `Handle` or `Title` columns
- Blank handles and titles
- Duplicate handles and variant SKUs
- Rows with a different number of fields from the header
- Empty files and unclosed quoted fields

## Exports

- A normalized CSV copy. Original headers are retained, and extra row values are preserved under generated `Extra Column N` headers.
- A JSON issue report.

## Privacy

The browser demo has no server upload or Shopify API connection. Use sample or non-sensitive data when testing.

## Limitations

This is an early prototype, not an official Shopify validator. It does not implement every Shopify CSV/import rule, guarantee importer compatibility, or modify a live store. Review all findings and exported data before using them.

## Project status

Prototype. Validation is limited to the checks listed above; this repository does not claim comprehensive Shopify compatibility.
