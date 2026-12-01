# Shopify CSV Preflight

**A local-first second check for Shopify-style product CSVs.** Find a small set of common catalogue-data problems before attempting an import, without connecting a store or uploading the file to a server.

> Experimental prototype. It is not an official Shopify validator and does not guarantee that Shopify will accept a file.

## Try it in under two minutes

1. Download or clone this repository.
2. Open `index.html` in a modern browser.
3. Choose `examples/sample_products.csv` to see the checker in action, or select a synthetic/redacted CSV of your own.
4. Review the row-level findings. Optionally download a padded CSV copy or JSON findings report.

No installation, account, Shopify login, API key, or server is required for the browser demo.

## Publish the browser demo

The repository includes a GitHub Actions workflow at `.github/workflows/deploy-pages.yml` that deploys the root folder to GitHub Pages whenever `main` is updated.

To activate the public site once:
1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. Wait for the **Deploy browser demo to GitHub Pages** workflow to finish.
4. GitHub will show the public site URL in the Pages settings and in the deployment workflow.

The expected project-site address is `https://shreaaya.github.io/shopify-csv-preflight/`; use it only after GitHub reports the deployment as successful.

## What it checks today

| Check | What it reports |
| --- | --- |
| Key columns | Missing `Handle` or `Title` columns |
| Header consistency | Duplicate column names after trimming spaces and ignoring case |
| Required values | Blank handles and titles |
| Variant identifiers | Repeated non-empty variant SKUs |
| Row structure | Rows with a different number of fields from the header |
| CSV parsing | Empty files and unclosed quoted fields |

Repeated `Handle` values are allowed because product variants commonly share a handle.

## Why local-first?

The browser demo reads the selected file in your browser tab. It does not upload the CSV, connect to your Shopify store, or ask for credentials. That makes it suitable for trying with synthetic or non-sensitive data without granting store access.

The Python CLI also reads and writes files locally.

## Python command-line tool

Requires Python 3.10 or newer. No third-party packages are required.

```bash
python shopify_preflight.py examples/sample_products.csv --output cleaned-copy.csv --report findings.json
```

The command prints a summary. It returns exit code `1` when required-field errors are found, `0` when no errors are found, and `2` when the input cannot be read.

## Exports

- **Padded CSV copy:** retains the original headers and preserves extra row values under generated `Extra Column N` headers. It does not claim to repair every import problem.
- **JSON findings report:** records the detected issues and their row/field locations.

Always keep your original file and review any exported copy before using it.

## Early-access testing and pilot interest

We are looking for **three Shopify merchants, ecommerce operators, or catalog-management freelancers** to try the prototype and tell us whether its checks catch problems that matter in a real workflow.

- [Open the tester and pilot discussion](https://github.com/shreaaya/shopify-csv-preflight/issues/1)
- [Try the live browser demo](https://shreaaya.github.io/shopify-csv-preflight/)
- [Read the pilot scope and safe-use boundaries](PILOT_SCOPE.md)

The current prototype is free to evaluate. If it proves useful in your workflow, you can express interest in a small paid pilot for agreed additional checks or workflow-specific improvements. **No paid work or payment is implied by trying the prototype; scope and price would be agreed in advance.** We are not claiming that the current prototype is a complete Shopify validator.

Please use the included sample or synthetic/redacted data only. Do not post customer records, confidential supplier files, passwords, API keys, or payment details in a public issue.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Current limitations

This is a narrow early prototype, not a complete implementation of Shopify's CSV specification. It does not check every required field, validate product options or image URLs, verify prices or inventory rules, guarantee importer compatibility, or modify a live store. A clean report means only that these current checks did not find an issue.

## Project status

The prototype and its current checks are experimental. Repeat usage and willingness to pay have not been validated. The next priority is to learn whether the current checks save operators time, then agree a narrow paid pilot only if a real workflow need is demonstrated.
