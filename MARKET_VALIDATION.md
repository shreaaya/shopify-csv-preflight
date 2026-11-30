# Market Validation Notes

_Last reviewed: 1 December 2026_

## Problem evidence

Shopify's own documentation describes several CSV import failure points:
- Header names and capitalization must match the expected template.
- CSVs should be UTF-8 encoded.
- Malformed quoting can trigger import errors.
- Product rows and variant rows have specific handle-based relationships.
- Product imports have a 15 MB file limit.

Sources:
- [Shopify: Using CSV files to import and export products](https://help.shopify.com/en/manual/products/import-export/using-csv)
- [Shopify: Importing products with a CSV file](https://help.shopify.com/en/manual/products/import-export/import-products)
- [Shopify: Troubleshooting product CSV imports](https://help.shopify.com/en/manual/products/import-export/common-import-issues)

## Existing alternatives and price signals

Public service listings show sellers offering Shopify CSV cleanup at displayed package prices ranging from roughly $9.90 to $149, depending on scope and row limits:
- [Upwork service: clean and format Shopify product CSV](https://www.upwork.com/services/product/development-it-clean-and-format-your-shopify-product-csv-or-excel-data-or-google-sheets-2120739683066266645)
- [Upwork service: cleaned Shopify product CSV with QA report](https://www.upwork.com/services/product/admin-customer-support-a-cleaned-shopify-product-csv-with-a-clear-qa-report-2123468047155513518)
- [Upwork service: CSV cleanup without guessing](https://www.upwork.com/services/product/admin-customer-support-an-import-ready-shopify-product-csv-cleaned-without-guessing-2119822074820873794)

These are advertised prices, not verified sales or proof of demand.

A Shopify Community post also describes a tool using the exact generic name “Shopify CSV Preflight”, with a free issue summary and a paid $9 report. This indicates direct competition and a naming collision risk, not proof that the competitor has paying customers:
- [Shopify Community discussion](https://community.shopify.com/t/shopify-csv-import-errors-free-preflight-check-before-uploading/700498)

## What this means

A generic CSV checker is not enough to stand out. The more plausible initial offer is a careful, human-reviewed catalogue QA report for a narrowly defined file, supported by the checker.

Potential differentiators:
- Offline/local processing, with no store login or API key.
- Clear row and column references for every finding.
- A change log and untouched original backup.
- No invented prices, SKUs, stock levels, or product facts.
- Clear separation between safe formatting fixes and decisions requiring the merchant.

## Hypothesis to test

A small merchant or Shopify freelancer may value a second pair of eyes on a supplier CSV before import. This is only a hypothesis. There are no confirmed customers, paid pilots, or revenue yet.

## Validation plan

1. Show the demo to five people who actually work with ecommerce catalogues.
2. Ask which CSV import problems they encounter most often.
3. Ask them to try the demo using a synthetic or redacted sample, not customer or confidential supplier data.
4. Record false positives and missed problems.
5. Only after repeated interest, test a small, clearly scoped paid audit with appropriate adult involvement for any age-restricted account, agreement, or payment process.

## Safety and scope

- Never ask for Shopify passwords, API tokens, customer records, or payment details.
- Do not request access to a live store.
- Do not claim that a clean report guarantees a successful import.
- Do not accept confidential or personal data in a public issue or forum post.
- Any paid work must follow applicable platform age rules and have a parent/guardian involved where required.
