"""Recover the clip-relative timestamp from the annotated frame."""
import json
from pathlib import Path

observations = json.loads(Path(__file__).with_name("observations.json").read_text("utf8"))
record, = observations["records"]
frame = record["frame"] - observations["origin_frame"]
print(round(1000 * frame / observations["fps"]))
