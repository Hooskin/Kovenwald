"""Read the current editorial sources rather than freezing campaign content in tests."""
import json
import subprocess
from pathlib import Path

def collection(name):
    files = sorted(str(p) for p in Path("_" + name).rglob("*") if p.suffix.lower() in {".md", ".markdown"})
    if not files:
        return []
    ruby = r"""
require 'yaml'
require 'json'
require 'date'
docs = ARGV.map do |path|
  match = File.read(path, encoding: 'UTF-8').match(/\A---[ \t]*\r?\n(.*?)^---[ \t]*\r?(?:\n|\z)/m)
  abort "#{path}: missing YAML front matter" unless match
  data = YAML.safe_load(match[1], permitted_classes: [Date, Time], aliases: true)
  abort "#{path}: front matter must be a mapping" unless data.is_a?(Hash)
  data.merge("source" => path)
end
puts JSON.generate(docs)
"""
    docs = json.loads(subprocess.check_output(["ruby", "-e", ruby, *files], text=True, encoding="utf-8"))
    for doc in docs:
        assert isinstance(doc.get("title"), str) and doc["title"].strip(), doc["source"]
        assert isinstance(doc.get("permalink"), str) and doc["permalink"].startswith("/" + name + "/") and doc["permalink"].endswith("/"), doc["source"]
        for field in ("tags", "sessions", "trivia"):
            if field in doc:
                assert isinstance(doc[field], list) and all(isinstance(x, str) for x in doc[field]), (doc["source"], field)
    assert len({doc["permalink"] for doc in docs}) == len(docs), name
    return docs

def page_path(url):
    return Path("_site") / url.strip("/") / "index.html"
