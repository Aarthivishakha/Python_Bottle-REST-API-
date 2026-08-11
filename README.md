# Bottle REST API / Microservice (Python 3.7)

A layered JSON microservice built with Bottle 0.12.25, the newest Bottle line
compatible with Python 3.7. It provides health checking and in-memory CRUD for
items, with validation, deterministic errors, tests, and 14 integrated analysis
tool triggers.

```bash
python setup.py test
python run.py
```

The service listens on `http://127.0.0.1:8080` by default.

## API

| Method | Path | Result |
|---|---|---|
| GET | `/health` | Service health and version |
| GET | `/api/v1/items` | List all items |
| POST | `/api/v1/items` | Validate and create an item |
| GET | `/api/v1/items/<id>` | Fetch one item |
| PUT | `/api/v1/items/<id>` | Validate and replace an item |
| DELETE | `/api/v1/items/<id>` | Delete an item |

Item input is JSON with a non-empty `name` and optional string `description`.
The application factory wires routes to the service, the service to the
thread-safe store, and JSON error handlers to all HTTP failures.

## Structure

- `app/__init__.py`: application factory and JSON error handling.
- `app/api/routes.py`: health and CRUD HTTP routes.
- `app/schemas/item.py`: request validation.
- `app/services/item_service.py`: use-case and not-found behavior.
- `app/repositories/item_store.py`: thread-safe in-memory persistence.
- `tests/test_api.py`: WSGI-level endpoint and error tests.
- `tool-triggers/`: all 14 tools connected to real service files.
- `run.py` / `wsgi.py`: development and WSGI entry points.

Current analyzers execute in an isolated Python 3.10+ environment while the
application source and Bottle dependency remain Python 3.7 compatible.
