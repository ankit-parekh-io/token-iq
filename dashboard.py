from pathlib import Path
import json
r=json.loads(Path('live.json').read_text())
assert r['mode']=='Meko'
Path(r['project']+'.html').write_text(Path('template.html').read_text().replace('PAYLOAD',json.dumps(r).replace('<',r'\u003c')))
