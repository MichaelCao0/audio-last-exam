"""Use visible swelling intervals and the measured gray area within each interval."""
from pathlib import Path
import json
o=json.loads(Path(__file__).with_name('observations.json').read_text())
areas=o['area']
fps=o['fps']; t0=o['source_video_start_s']-o['audio_start_s']
peaks=[]
for left,right in o['visible_swells']:
    assert left<right and (not peaks or left>peaks[-1])
    j=max(range(left,right+1), key=lambda frame: areas[frame-257])
    assert left<j<right and areas[j-257]>max(areas[left-257],areas[right-257])
    peaks.append(j)
assert peaks==o['manual_peak_frames'],peaks
assert all(o['first_withheld_s']<=j/fps+t0<o['audio_end_s'] for j in peaks)
assert all(j in o['inspection_frames'] for j in peaks)
print(json.dumps([int(t0+j/fps) for j in peaks]))
