# IT Automation Toolkit

Small, practical scripts from six years of IT and network operations — the checks I run to keep hosts, accounts, and backups healthy, automated with plain Python.

## Features
- **health_check.py** — DNS resolution and open-port checks (80, 443, 3389) for a list of hosts, with a CSV report
- **user_audit.py** — flags stale user accounts from a CSV export (configurable inactivity window)
- **backup_check.py** — verifies backup files exist and are fresh (age check with a configurable limit)
- **report.py** — shared CSV/console reporting helpers used by the other scripts
- Zero external dependencies: Python standard library only

## Tech stack
- Python 3 (standard library: `socket`, `csv`, `datetime`, `pathlib`)
- CSV in / CSV out, so results drop straight into Excel or a ticketing workflow

## Run
```bash
python health_check.py hosts.txt
python user_audit.py users.csv --days 90
python backup_check.py /path/to/backups --max-age-days 2
```

## Sample output
Sample run of `health_check.py` against two public hosts:

```text
{'host': 'github.com', 'dns': 'resolved', 'ports_open': '80,443', 'checked_at': '2026-12-30 21:54:00'}
{'host': 'google.com', 'dns': 'resolved', 'ports_open': '80,443', 'checked_at': '2026-12-30 21:54:01'}
```

Both hosts resolved in DNS and answered on ports 80 and 443; the same rows are written to `health_report.csv` for record-keeping.

## Project structure
```text
health_check.py   DNS + port checks, CSV report
user_audit.py     stale-account audit from CSV
backup_check.py   backup existence/freshness check
report.py         shared reporting helpers
```

## Roadmap
- [ ] Email/Teams alert when a host or backup check fails
- [ ] Microsoft 365 / Active Directory export support for user_audit.py
- [ ] Parallel host checks for large host lists
- [ ] Scheduled runs with a summary dashboard

Author: Usman Saleem — IT Operations / Website & CMS Administrator
