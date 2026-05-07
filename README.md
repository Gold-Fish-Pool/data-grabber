# IMT Data Backup Tool

Fetches data from IMT OData APIs across dev, test, and prod landscapes and saves each entity as a CSV file.

---

## Prerequisites

- Python 3.10+
- Access to a valid IMT session cookie for the target landscape

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repo-url>
cd claude-skills
```

### 2. Create and activate a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your session cookie

```bash
cp .env.sample .env
```

Open `.env` and replace the placeholder with your actual session cookie:

```
COOKIE="your-session-cookie-here"
```

> To get your cookie: log in to the IMT app in a browser, open DevTools → Network, copy the `Cookie` header value from any API request.

---

## Usage

### Back up all entities from a landscape

```bash
python main.py --landscape dev
python main.py --landscape test
python main.py --landscape prod
```

### Back up specific entities only

```bash
python main.py --landscape dev --entities User Role Request
```

### Custom output and log directories

```bash
python main.py --landscape prod --output-dir /path/to/backups --log-dir /path/to/logs
```

---

## Output

**CSV files** are written to:
```
backups/<landscape>/<YYYY-MM-DD>_<Entity>.csv
```

**Log files** are written to:
```
logs/<landscape>/<YYYY-MM-DD_HH-MM-SS>.log
```

Example after running against dev:
```
backups/
  dev/
    2026-05-06_User.csv
    2026-05-06_Request.csv
    ...
logs/
  dev/
    2026-05-06_14-30-00.log
```

---

## Available Entities

All landscapes expose the same 11 entities:

| Entity | Description |
|--------|-------------|
| `User` | IMT users |
| `Request` | Service requests |
| `RequestStatus` | Status values for requests |
| `RequestType` | Request type definitions |
| `RequestActionLog` | Audit log of request actions |
| `Approver` | Approver assignments |
| `ApproverStatus` | Status values for approvers |
| `DefaultApprovers` | Default approver configuration |
| `Role` | User roles |
| `System` | Managed systems |
| `SystemLog` | System-level audit log |

---

## Project Structure

```
main.py           CLI entry point
config.py         Landscape URLs, entity list, .env loading
fetcher.py        Paginated OData fetch loop
writer.py         CSV output
logger.py         File + console logging setup
docs/
  landscapes.md   Full landscape API URLs
.env.sample       Environment variable template
requirements.txt  Python dependencies
```
