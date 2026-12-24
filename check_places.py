"""Validate the public data embedded in the standalone map. Uses only Python's standard library."""
from datetime import date
from pathlib import Path
import json
from urllib.parse import urlparse

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")


def data_after(marker):
    return json.JSONDecoder().raw_decode(html.split(marker, 1)[1].lstrip())[0]


towns = data_after("const towns=")
places = data_after("/*DATA*/")
positions = data_after("const positions=")
maps = data_after("const maps=")
ids = {p["id"] for p in places}
assert len(ids) == len(places) and set(positions) == ids
assert all(set(m["anchors"]) == ids for m in maps)
assert next(iter(towns)) == "Indio"
for p in places:
    key = p["id"]
    if "until" in p:
        assert date.fromisoformat(p["until"]).isoformat() == p["until"], key
    assert p["cat"] in {"Views", "Hidden", "Experiences", "Events", "Walks", "Tennis"}, key
    assert all(p[field].strip() for field in ("name", "kind", "city", "via", "tip", "cost")), key
    assert isinstance(p["free"], bool) and isinstance(p.get("age21", False), bool), key
    if p["free"]:
        assert "free" in p["cost"].lower(), key
    if "freeOption" in p:
        option = p["freeOption"]
        assert p["free"] and option["cost"].startswith("Free"), key
        assert all(option[field].strip() for field in ("kind", "via", "tip")), key
        assert option["sourceIndices"] and all(
            0 <= i < len(p["sources"]) for i in option["sourceIndices"]
        ), key
    assert 33.4 <= p["lat"] <= 34.12 and -116.68 <= p["lng"] <= -115.75, key
    assert len(positions[key]) == 4, key
    assert p["sources"], key
    for purpose, url, publisher in p["sources"]:
        assert purpose.strip() and publisher.strip(), key
        assert urlparse(url).scheme == "https" and urlparse(url).hostname, key
    if p.get("sv"):
        assert "map_action=pano" in p["sv"] and urlparse(p["sv"]).hostname == "www.google.com", key
    assert set(p["drives"]) == set(towns), key
    for minutes, miles in p["drives"].values():
        assert minutes > 0 and miles >= 0, key

print(f"{len(ids)} places, {len(towns)} towns, {len(ids) * len(towns)} routes checked.")
