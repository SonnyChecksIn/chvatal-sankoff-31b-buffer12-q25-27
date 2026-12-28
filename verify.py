"""Offline proof reconstruction. All reported rates must pass both integer checkers."""
import subprocess,sys,os,tempfile,hashlib
from fractions import Fraction as F
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
here=Path(__file__).resolve().parent
rates={25: 18918840899557, 26: 18587637615661, 27: 18267539504651}
hashes={25: '2089cf2962a1e01fd29b251243c0df2c7ec59e6f8289e21e49af013e391af7cb', 26: '21f914bba4508ccdac6a07082133f7b56cd6923479727f61210bf80cbd92af61', 27: '9620b0bba50e5b687434ee75892a358d9284a65896885a2f0d020ff7fff4479e'}
def need(b):
    if not b:raise ValueError('unexpected replay')
def analytic(q):
    # Lower enclosure of every admissible RHS of Xu (8), including all D.
    bound=F(12,q)
    for i in range(1000,12000):
        L,R=F(i,1000),F(i+1,1000)
        u,v=1/(1+L),1/(1+R)
        total=L/q+v
        for d in range(1,i//1000+1):
            z=u*(1-u)**d
            total-=F(q-1,q)**(d-1)*z*(1-(d+1)*v)/(1-z)/q
        bound=min(bound,total)
    return F((bound*10**7)//1,10**7)
def endpoint(q):
    u=F(3*q+54,32*q)+F(rates[q],10**14)
    high=u*10**14//1+1
    prev=analytic(q)
    need(u<F(high,10**14)<prev)
    return f'q={q} exact {u} < 0.{high} comparison floor {prev}'
def run(q):
    path=tmp/f'q{q}.bin'
    law=here/f'q{q}.law'
    args=[str(tmp/'check'),str(q),str(law),str(path)]
    a=subprocess.check_output(args,text=True)
    need(int(a.split()[-1])==rates[q] and path.stat().st_size==4213597*9)
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    need(digest==hashes[q])
    cmd=[str(tmp/'independent'),str(q),str(rates[q]),str(law),str(path)]
    b=subprocess.check_output(cmd,text=True)
    def reject(c):
        need(subprocess.run(c,capture_output=True).returncode==1)
    reject(cmd[:2]+[str(rates[q]-1)]+cmd[3:])
    with path.open('r+b') as f:
        f.seek(8)
        first=f.read(1)
        need(first!=bytes([8]))
        f.seek(8)
        f.write(bytes([8]))
    reject(cmd)
    b+='rate minus one and absent length-eight action rejected\n'
    if q==25:
        bad=tmp/'bad.law'
        for s in ['0 -1 5','0 0 0','0 1 0','1 1 1','0 1 1\n0 1 1']:
            bad.write_text(s+'\n')
            reject(args[:2]+[str(bad),'-'])
        lines=law.read_text().splitlines()
        row=next(i for i,l in enumerate(lines) if l.startswith('00 '))
        w,a0,a1,a2,a3=lines[row].split()
        need(32*int(a0)-129*int(a1)==-25)
        lines[row]=' '.join((w,str(int(a0)+1),a1,a2,a3))
        bad.write_text('\n'.join(lines)+'\n')
        reject(args[:2]+[str(bad),'-'])
        # Restore the unmodified action file before checking a local mutation.
        with path.open('r+b') as f:
            f.seek(8)
            f.write(first)
        need(hashlib.sha256(path.read_bytes()).hexdigest()==digest)
        reject(cmd[:3]+[str(bad),str(path)])
        control=subprocess.check_output([sys.executable,"-BISOWerror",here/"tight.py",tmp/"independent",path],text=True)
        need(control==(here/"tight.log").read_text())
        b+=control
        b+='five malformed inputs and +1 law rejected, latter by both checkers\n'
    path.unlink()
    return a+b+digest+'\n'+endpoint(q)
if __name__=='__main__':
    if sys.argv[1:]==['--summary']:
        print('Arithmetic only, no finite witness replay')
        for q in sorted(rates):print(endpoint(q))
    else:
        todo=list(map(int,sys.argv[1:])) or list(sorted(rates))
        need(len(set(todo))==len(todo) and set(todo)<=set(rates))
        with tempfile.TemporaryDirectory() as d:
            tmp=Path(d)
            for stem in ['check','independent']:
                subprocess.run(['g++','-O3','-std=c++17',str(here/(stem+'.cpp')),'-o',str(tmp/stem)],check=True)
            with ThreadPoolExecutor(max_workers=int(os.environ.get('JOBS','1'))) as pool:
                for v in pool.map(run,todo):print(v,flush=True)
