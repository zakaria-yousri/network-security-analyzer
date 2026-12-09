# Network Security Analyzer

Offline asset posture review for imported lab inventories. It does not scan hosts.

### Asset posture overview

Six imported lab assets and their risk summary appear above the inventory table.

![Asset posture overview](docs/screenshots/01-dashboard.png)

**Project-list connection:** closest to **Simple Vulnerability Scanner**, Beginner, section item **#5** and overall item **#8** in the current list. This implementation reviews imported inventory and port signals; it does not perform active vulnerability scanning or CVE matching.

## Features

- Risk and service indicators for imported asset inventories.
- Relationship view built from connected host labels.
- Searchable asset table and detail panel.
- SQLite assessment history and CSV export.

## Run on Windows

Requires Python 3.10+. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000. Import JSON records with host and ports; ip and connected_to are optional. First run installs dependencies. Saved assessments are local in runs.db.

## API

GET /api/sample · POST /api/analyze · GET /api/history · GET /api/runs/{id} · GET /api/export/{id}

## Example assessment

- **Observation:** the sample contains six assets; legacy-plc lists port 23 and fileserver lists ports 445 and 3389, which the demo rules flag.
- **Evidence:** the dashboard shows imported hosts, ports, risk labels, and connected asset labels. Re-run with sample.json.
- **Inference:** verify whether these services are expected with the asset owner and review compensating controls.
- **Limit:** the app did not connect to the listed addresses. Imported port values do not prove reachability or vulnerability.

## Result summary

The bundled inventory has **6 assets, 2 high-risk signals, 4 flagged service signals, and 1 device marked for review**. Reports can be saved locally and exported as CSV.

## Method and limitations

Ports 21, 23, 445, and 3389 are review signals; 23 and 3389 receive High risk. These are prioritization heuristics, not vulnerability findings. Keep the app bound to localhost; it has no authentication or production deployment controls.

## Tests

~~~powershell
python -m unittest discover -s tests -v
~~~

See STUDY_GUIDE.md for the code walkthrough. MIT License.

## Screenshots

Captured from the running app at 1920 × 1080.

![Asset posture overview](docs/screenshots/01-dashboard.png)

### Selected device details

This view ties the selected host to its address, listed ports, and linked assets.

![Selected device details](docs/screenshots/02-device-details.png)

### High-risk asset filter

The filter narrows the inventory to records that the local rules marked for review.

![High-risk asset filter](docs/screenshots/03-high-risk-assets.png)

### Inventory import dialog

The importer accepts lab inventory records without making network connections.

![Inventory import dialog](docs/screenshots/04-import-inventory.png)

### Saved assessment history

Previous local reviews can be reopened for comparison or CSV export.

![Saved assessment history](docs/screenshots/05-assessment-history.png)
