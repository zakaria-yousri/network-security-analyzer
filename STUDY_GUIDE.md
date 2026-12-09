# Study Guide: Network Security Analyzer

## Request flow

The browser loads index.html through FastAPI. The interface fetches the bundled sample or accepts imported JSON, sends it to POST /api/analyze, and renders the returned result. The API saves analysis output in the SQLite runs table. /api/history lists runs, /api/runs/{id} reopens one, and /api/export/{id} returns CSV.

## Main backend functions

- app.py connect creates or opens runs.db and initializes the runs table. analyze enforces the record-count limit, calls the engine, and saves the result. The other routes read sample data, list and reopen reports, and export CSV.
- engine.py review validates input and applies the application rule. Invalid values raise ValueError, which the API turns into an HTTP 400 response.

## Input schema

Each asset has host, ports, optional ip, and optional connected_to labels.

## Analysis logic

review validates every asset and its port numbers. It marks ports 21, 23, 445, and 3389 for review; ports 23 and 3389 are High risk. Results also include the supplied IP and related host labels.

## Dashboard logic

The overview metrics and risk distribution are based on saved analysis rows. The relationship view displays connected_to values from the inventory. Select a hostname to inspect details. Search and risk filters affect the table; import opens a dialog; export downloads the current saved run as CSV.

## Security concepts

- Validate data types and limits before processing.
- Use parameterized SQLite queries so values are not treated as SQL syntax.
- Use textContent in the browser to show imported values as text rather than executable markup.
- CSV formula-leading values are prefixed by the export route to reduce spreadsheet formula injection risk.
- The development server binds to localhost and has no authentication; do not expose it on a network.

An exposed port is an inventory fact and a prompt for context, not proof of vulnerability. No scan is initiated.

## Interview walkthrough

Start with the analyze route. Explain how it validates the request, calls review, stores the report, and returns the run ID. Then walk through one analysis rule and one browser control. Explain one limitation so that the finding is presented with appropriate scope.
