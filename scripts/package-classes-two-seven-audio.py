"""Package completely measured Sulafat batches into per-class catalogs, never partial packs."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = Path("/tmp/sulafat-c2-c7")
plan = json.loads(Path("/tmp/sulafat-classes-two-seven-plan.json").read_text())
batches = json.loads((WORK / "batches.json").read_text())
measured = {}
urls = []
for batch in batches:
    bid = batch["id"]
    pointer = ROOT / f"src/assets/audio/sulafat-classes-2-7-{bid}.mp3.asset.json"
    url = json.loads(pointer.read_text())["url"]
    urls.append(url)
    for row in json.loads((WORK / f"{bid}-aligned.json").read_text()):
        if row.get("ratio", 0) < 0.75 or row.get("end", 0) <= row.get("start", 0):
            raise RuntimeError(f"Unresolved recording boundary: {row['id']} {row['text']}")
        measured[row["id"]] = {**row, "url": url}
existing = json.loads((ROOT / "src/lib/voice-pack-greetings.json").read_text())
catalogs = {n: {} for n in range(2, 8)}
for entry in plan:
    if entry.get("existingUrl"):
        recording = next(row for row in existing if row["key"] == entry["existingKey"])
    else:
        recording = measured[entry["id"]]
    for key in entry["keys"]:
        clip = {"key": key, "url": recording["url"], "start": recording["start"], "end": recording["end"], "words": recording["words"], "voice": "Sulafat", "rate": "+0%"}
        for topic in entry["topics"]:
            n = int(topic.split(".")[0])
            if n not in catalogs:
                raise RuntimeError(f"Out-of-scope topic: {topic}")
            catalogs[n][key] = clip
for n, catalog in catalogs.items():
    target = ROOT / f"src/lib/voice-pack-class{n}.json"
    if target.exists():
        raise RuntimeError(f"Refusing to overwrite a catalog: {target}")
    target.write_text(json.dumps(list(catalog.values()), ensure_ascii=False, separators=(",", ":")))
    print(f"Class {n}: {len(catalog)} keys, {target.stat().st_size} bytes")
(ROOT / "src/lib/voice-pack-curriculum-urls.json").write_text(json.dumps(urls, separators=(",", ":")))
print(f"Packaged {len(plan)} unique takes across {len(batches)} measured audio batches.")