# ABC Management

ABC Management is a college inventory project. The local demo lets you search stock by name, compare quantities with per-resource limits, and add inventory records. It uses Django, SQLite, and a small read-only JSON API.

## Preview

<!-- The preview shows the synthetic demo data, not customer data. -->
![ABC Management inventory demo](docs/inventory-demo.png)

## Run locally

Use Python 3.11 or newer. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 127.0.0.1:8000
```

On Windows, activate the environment with `.venv\Scripts\activate` in Command Prompt or `.venv\Scripts\Activate.ps1` in PowerShell. Open **http://127.0.0.1:8000/** after starting the server. Try searching for “label” or adding a resource with 6 units in stock and a maximum of 10. The seed command can be run again without duplicating its records.

## How it works

- **Data:** SQLite tables for inventory locations, resource types, and stock records. Foreign keys link stock records to the corresponding location and type.
- **Dashboard:** Django handles search, form validation, and rendering. The local form rejects stock counts above the resource maximum.
- **API:** Django REST Framework serializers expose read-only JSON at `/api/inventory/`, `/api/resourceType/`, and `/api/abcResource/`. The original React files are retained as a coursework prototype and aren't needed to run the current demo.

```bash
python manage.py check
python manage.py test
```

This is a **local-only demo** with synthetic seed data and no user accounts. Do not deploy it as-is or use it with real inventory or customer information. The runtime creates `demo.sqlite3`; no bundled database is required.
