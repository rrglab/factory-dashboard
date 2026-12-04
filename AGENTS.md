# Agent entry point — factory-dashboard

`render.py` renders registry JSON to local HTML. `registry/` and `examples/registry.json` provide the data structure and sample. Read [README.md](README.md) for project scope.

## Verify locally

Use Python 3.11+ from a clean checkout. Run only the fixture commands below; report the exact revision, results and any skips.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python render.py examples/registry.json dashboard.html
```

## Boundaries

Use the bundled synthetic registry. Generated HTML reflects submitted status and dependencies; it does not check runtime ownership, delivery, or actual progress. Do not publish an internal registry or live records.
