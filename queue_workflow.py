"""Inspect the API graph offline or explicitly queue one local render."""
import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--queue", action="store_true")
args = parser.parse_args()
graph = json.loads(Path(__file__).with_name("workflow_api.json").read_text())
visited = set()


def visit(key, ancestors):
    if key in ancestors or key not in graph:
        raise ValueError(f"Broken link or cycle at {key}")
    if key in visited:
        return
    for value in graph[key]["inputs"].values():
        if isinstance(value, list):
            visit(value[0], ancestors | {key})
    visited.add(key)


visit("44", set())
if visited != set(graph):
    raise ValueError("Unreachable nodes")
print(len(graph), "connected nodes")
if args.queue:
    request = Request("http://127.0.0.1:8188/prompt",
                      data=json.dumps({"prompt": graph}).encode(),
                      headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=30) as response:
        print(json.load(response))
