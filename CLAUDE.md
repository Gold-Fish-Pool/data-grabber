# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

Automated tool that fetches data from IMT OData APIs hosted across dev, test, and prod landscapes and backs them up as CSV files into a local folder.

## Landscape Configuration

The tool targets three environments. Full base URLs are in [docs/landscapes.md](./docs/landscapes.md).

| Landscape | Base URL pattern |
|-----------|-----------------|
| dev | `https://sapit-services-dev-stork-infrastructure-monitoring-app-5937a716.cfapps.eu10-004.hana.ondemand.com/v2/Admin` |
| test | `https://sapit-services-test-penguin-infrastructure-monitoring-a31730fea.cfapps.eu10-004.hana.ondemand.com/v2/Admin` |
| prod | `https://sapit-services-prod-emu-infrastructure-monitoring-app-approuter.cfapps.eu10-004.hana.ondemand.com/v2/Admin` |

Authentication uses a session **cookie** supplied via `.env`:
```
COOKIE="<session-cookie-value>"
```
Copy `.env.sample` to `.env` and fill in the cookie before running.

## OData Entities

All three landscapes expose the same 11 entities:
`User`, `RequestStatus`, `RequestType`, `ApproverStatus`, `DefaultApprovers`, `Approver`, `Role`, `System`, `Request`, `RequestActionLog`, `SystemLog`

## OData Pagination

The API returns a maximum of **1000 records per call**. Use `$top` / `$skip` to paginate until a response returns fewer records than `$top`:

```
GET <base-url>/<Entity>?$top=1000&$skip=0
GET <base-url>/<Entity>?$top=1000&$skip=1000
...
```

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Copy and fill in the session cookie
cp .env.sample .env

# Backup all entities from a landscape
python main.py --landscape dev
python main.py --landscape test
python main.py --landscape prod

# Backup specific entities only
python main.py --landscape dev --entities User Role Request

# Write CSVs to a custom folder
python main.py --landscape prod --output-dir /path/to/backup
```

## Architecture

```
main.py       CLI entry point — parses args, orchestrates fetch + write per entity
config.py     Landscape base URLs, entity list, .env loading, request headers
fetcher.py    Paginated OData GET ($top/$skip loop); returns list of dicts
writer.py     Writes records to backups/<landscape>/YYYY-MM-DD_<Entity>.csv
logger.py     Configures a file logger writing to logs/<landscape>/YYYY-MM-DD_HH-MM-SS.log
```

## Key Design Principles

- Select the target landscape (dev / test / prod) at runtime via CLI argument or config.
- Output CSV files organized by landscape and timestamp to avoid overwrites (e.g., `backups/prod/2026-05-06_User.csv`).
- Each backup run must be idempotent — re-running produces a consistent snapshot.
- Paginate all entity fetches; never assume a single response contains all records.
- Cookie is read from `.env` and injected into every HTTP request header.
- Always capture the errors in detail and log them in into the log folder (e.g. `logs/dev/2026-06-06-20-30-00.log`)
