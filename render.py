"""Render a caller-supplied registry as a static local dashboard."""
import argparse
import html
import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
STYLE = '\n body{font-family:-apple-system,Segoe UI,Roboto,sans-serif;margin:0;background:#0f172a;color:#e2e8f0}\n header{padding:20px;background:#1e293b;border-bottom:2px solid #334155}\n h1{margin:0;font-size:1.4rem}\n .sub{color:#94a3b8;font-size:.85rem;margin-top:4px}\n .wrap{padding:16px;max-width:900px;margin:0 auto}\n section{margin-bottom:28px}\n h2{font-size:1.1rem;border-left:4px solid #3b82f6;padding-left:10px}\n .card{background:#1e293b;border:1px solid #334155;border-radius:8px;padding:12px;margin:8px 0}\n .card-h{font-weight:600;font-size:.98rem}\n .meta{color:#94a3b8;font-size:.8rem;margin-top:4px}\n a{color:#60a5fa;text-decoration:none}\n .badge{display:inline-block;color:#0f172a;font-size:.7rem;font-weight:700;padding:2px 7px;border-radius:10px;margin-left:6px;vertical-align:middle}\n .count{color:#94a3b8;font-size:.8rem}\n'

def render(registry):
    schema = json.loads((ROOT / "registry/factory.schema.json").read_text())
    Draft202012Validator(schema).validate(registry)
    ids = [f["id"] for f in registry["factories"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate factory IDs")
    known = set(ids)
    for f in registry["factories"]:
        if not set(f["depends_on"]) <= known:
            raise ValueError("Unknown dependency: " + f["id"])
    def esc(value):
        return html.escape(str(value), quote=True)
    def values(items):
        return esc(", ".join(items)) if items else "None declared"
    cards=[]
    for f in sorted(registry["factories"],key=lambda f:f["id"]):
        cards.append(
            '<article class="card"><h2>'+esc(f["name"])+'</h2>'
            '<p class="meta">'+esc(f["id"])+' · '+esc(f["type"])+'</p>'
            '<p>Declared state: '+esc(f["state"])+'</p>'
            '<p>Repository: '+esc(f["repository"])+'</p>'
            '<p>Owns: '+values(f["owns"])+'</p>'
            '<p>Inputs: '+values(f["inputs"])+'</p>'
            '<p>Outputs: '+values(f["outputs"])+'</p>'
            '<p>Dependencies: '+values(f["depends_on"])+'</p></article>'
        )
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Factory Dashboard</title><style>'+STYLE+'</style></head><body>'
            '<header><h1>Factory Dashboard</h1><p>Declared registry snapshot — not live verification</p>'
            '<p>Source: '+esc(registry["canonical_registry"])+'</p></header>'
            '<main class="wrap">'+''.join(cards)+'</main></body></html>')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry",type=Path)
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    args.output.write_text(render(json.loads(args.registry.read_text())),encoding="utf-8")

if __name__=="__main__":
    main()
