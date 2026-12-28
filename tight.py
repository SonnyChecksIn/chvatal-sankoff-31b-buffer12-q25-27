"""Boundary test on a specific action in the original q=25 potential table."""
from pathlib import Path
import hashlib,subprocess,sys,tempfile
def need(v):
    if not v:raise ValueError('tight row test')
def run(exe,table,law):
    raw=table.read_bytes()
    need(hashlib.sha256(raw).hexdigest()=='2089cf2962a1e01fd29b251243c0df2c7ec59e6f8289e21e49af013e391af7cb')
    word='012340111122'
    k,r=2,18918840899557
    idx=3696818
    pos=idx*9
    v=int.from_bytes(raw[pos:pos+8],'little',signed=True)
    need(v==113694200708271 and raw[pos+8]==k)
    rows=[list(map(int,x.split()[1:])) for x in law.read_text().splitlines() if x.split()[0]==word[:k]]
    need(len(rows)==1)
    m=sum(rows[0])
    n=sum(i.bit_count()*a for i,a in enumerate(rows[0]))
    z=39751552795039*m-10**14*n
    need(m<=z<2*m and z==60874608084604)
    with tempfile.TemporaryDirectory() as tmp:
        bad=Path(tmp)/'change.bin'
        for change,status in ((1,0),(2,1)):
            bad.write_bytes(raw[:pos]+(v-change).to_bytes(8,'little',signed=True)+raw[pos+8:])
            result=subprocess.run([exe,'25',str(r),law,bad],capture_output=True)
            need(result.returncode==status)
            print('q=25 row',idx,word,'V minus',change,'accepted' if not status else 'rejected',flush=True)
if __name__=='__main__':run(Path(sys.argv[1]).resolve(),Path(sys.argv[2]),Path(__file__).resolve().parent/'q25.law')
