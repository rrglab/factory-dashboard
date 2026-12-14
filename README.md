# Factory Dashboard

Render a local registry of factories, their declared ownership, dependencies and lifecycle state as a static HTML dashboard. This is a read-only presentation tool, not a live monitoring system or authoritative registry.

**Using an AI agent?** Start with [AGENTS.md](AGENTS.md) for the verification commands, source entry points and limits.

## Quick start

```sh
git clone https://github.com/rrglab/factory-dashboard.git
cd factory-dashboard
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python render.py examples/registry.json dashboard.html
```

Open dashboard.html in your browser. Replace the synthetic registry with your own authorized registry JSON. The schema validates structure; rendering does not verify actual work, status or dependencies at runtime. No network, production registry, live PR records or private business information are included.

Python 3.11+. [RSAL 1.0](LICENSE), source-available.

## Licensing (prospective)
[RSAL 1.0](LICENSE): up to two commercial human users free; from the third a commercial license is required. AI agents do not count. Prior MIT grants remain valid. [Paid subscriptions](https://github.com/rrglab/rrglab/blob/main/COMMERCIAL-SUBSCRIPTION-POLICY.txt).
