"""Meko CLI adapter. In-memory mode is explicit and never used as fallback."""
import json,time,uuid,subprocess,zlib,base64,sys
from pathlib import Path

class Store:
    def __init__(self,project,live=False):
        self.live=live
        self.prefix=project.lower()+'-'+uuid.uuid4().hex[:8] if live else 'fixture'
        self.packs={}
        self.local={}
        self.log=[]
    def record(self,role,op,pack,key,started,rank=None):
        self.log.append(dict(id=len(self.log)+1,role=role,op=op,scope=pack,key=key,
                             rank=rank,ms=round((time.perf_counter()-started)*1000,3)))
    def put(self,role,scope,key,value):
        if scope not in self.packs:
            self.packs[scope]=self.prefix+'-'+scope
            if self.live:
                subprocess.run(['meko-cli','create_datapack',self.packs[scope]],check=True)
        t=time.perf_counter()
        note='Record '+key+' '+json.dumps(value,separators=(',',':'))
        if self.live:
            subprocess.check_output(['meko-cli','add_memory',note,'--datapack',self.packs[scope],'--json'],timeout=60)
        else:self.local[scope,key]=note
        self.record(role,'write',scope,key,t)
    def get(self,role,scope,key):
        t=time.perf_counter()
        prefix='Record '+key+' '
        for _ in range(3):
            if self.live:
                reply=subprocess.check_output(['meko-cli','search',key,'--datapack',self.packs[scope],'--limit','20','--json'],timeout=60)
                hits=[m['memory'] for m in json.loads(reply)['results'].get('memory') or []]
            else:hits=[self.local[scope,key]]
            for rank,note in enumerate(hits,1):
                if note.startswith(prefix):
                    self.record(role,'read',scope,key,t,rank)
                    return json.loads(note[len(prefix):])
            time.sleep(.5)
        raise LookupError(key)

def execute(project,run):
    s=Store(project,'--live' in sys.argv)
    report=run(s)
    report.update(project=project,packs=s.packs,log=s.log,mode='Meko' if s.live else 'Fixture')
    raw=json.dumps(report,separators=(',',':')).encode()
    Path('live.json' if s.live else 'fixture.json').write_bytes(raw)
    enc=base64.b64encode(zlib.compress(raw,9)).decode()
    for i in range(0,len(enc),3000): print('REPORTPART='+enc[i:i+3000])
