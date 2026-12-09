# Network Security Analyzer

![Asset list and risk summary](docs/screenshots/01-dashboard.png)

This app reviews an asset list you import. It marks a few port numbers for follow-up. It does not scan computers or check for CVEs.

It is a small version of the **Simple Vulnerability Scanner** idea in the 70-project list (Beginner, overall item 8).

## Run

Requires Python 3.10 or later. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000. Load the sample inventory or import your own JSON file.

## Example

The sample has six assets. The app marks the listed Telnet service on legacy-plc and a few file-server services for review. Check with the asset owner before changing anything. These records are sample data and the app does not connect to the listed addresses.

## Screenshots

### Asset summary
![Summary](docs/screenshots/01-dashboard.png)

### One asset
![Asset details](docs/screenshots/02-device-details.png)

### Risk filter
![Filtered asset list](docs/screenshots/03-high-risk-assets.png)

### Import
![Import window](docs/screenshots/04-import-inventory.png)

### Past reviews
![Assessment history](docs/screenshots/05-assessment-history.png)

## Tests and limits

Run python -m unittest discover -s tests -v. A port in an imported file does not prove that a service is reachable or vulnerable. The app runs locally and has no login.

MIT License.