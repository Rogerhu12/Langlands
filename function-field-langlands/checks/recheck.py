"""Run finite checks with assertions enabled. Partial names select one or more scripts."""
from pathlib import Path
import sys,os,subprocess,hashlib,json,time,platform
import numpy,sympy
home=Path(__file__).resolve().parent
work=(home/'work') if (home/'work').is_dir() else home.parents[2]
jobs=["root/book/check_91.py","root/Rbook56-root-walls.py","local_packets/triality_plane.py","root/R297-four-A1.py","root/R298-check-ratios.py","root/R363-check-pdet.py","root/R322-cyclic-tori.py","spectral_geometry/verify_R322_dual.py","local_packets/book/check-relative.py","root/R296-relative-determinants.py","local_packets/bridge_cert.py","local_packets/bridge7_levi_cert.py"]
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
out=home/'calculations'
out.mkdir(exist_ok=True)
files=[u for u in jobs if not sys.argv[1:] or any(x in Path(u).name for x in sys.argv[1:])]
if not files:raise SystemExit('Nothing selected')
bad=0
for name in files:
    f=work/name
    t=time.monotonic()
    print('Running',name,flush=True)
    cert=work/'spectral_geometry/R322-certificate.json'
    if f.name=='verify_R322_dual.py' and not cert.exists():raise SystemExit('certificate file missing')
    p=subprocess.run([sys.executable,'-X','utf8','-B',str(f)],cwd=f.parent,capture_output=True,env=dict(os.environ,PYTHONOPTIMIZE='',PYTHONIOENCODING='utf-8',PYTHONHASHSEED='0',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1'))
    dt=time.monotonic()-t
    log=(out/(f.stem+'.txt'))
    log.write_bytes((p.stdout+p.stderr).replace(b'\r\n',b'\n'))
    item={'source':name,'sha256':sha(f),'output':log.name,'exit':p.returncode,'seconds':round(dt,3),'python':platform.python_version(),'numpy':numpy.__version__,'sympy':sympy.__version__}
    (out/(f.stem+'.json')).write_text(json.dumps(item,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('  exit',p.returncode,'elapsed %.2f'%dt,'s',log.stat().st_size,'bytes',flush=True)
    if p.returncode:
        print(p.stderr.decode(errors='replace')[-520:])
        bad+=1
if bad:sys.exit(1)
