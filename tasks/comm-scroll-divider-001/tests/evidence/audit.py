import hashlib,json,math
from pathlib import Path
root=Path(__file__).parent
obs=json.loads((root/'observations.json').read_text())
for row in obs['evidence']:
 assert hashlib.sha256((root/row['file']).read_bytes()).hexdigest()==row['sha256']
threshold=obs['source_height']/6
answer=[]
for a,b in zip(obs['evidence'][::2],obs['evidence'][1::2]):
 assert a['source_frame']+1==b['source_frame'] and a['center_y_in_source']>=threshold>b['center_y_in_source']
 answer.append(round(1000*(b['source_frame']-obs['clip_first_frame'])/obs['source_fps']))
print(json.dumps(answer))
