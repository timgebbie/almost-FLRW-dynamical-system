"""Run the reference build in a disposable copy and verify the recorded bytes."""
from pathlib import Path
import hashlib, os, shutil, subprocess, sys, tempfile
from importlib.metadata import version

ROOT=Path(__file__).resolve().parents[1]
def verify(base):
    for line in (ROOT/'FILE-MANIFEST-SHA256.txt').read_text().splitlines():
        digest,name=line.split('  ',1)
        if hashlib.sha256((base/name).read_bytes()).hexdigest()!=digest:
            raise SystemExit(f'Checksum mismatch in {name}')

def main():
    verify(ROOT)
    print('Python',sys.version.split()[0],flush=True)
    for spec in (ROOT/'requirements.txt').read_text().splitlines():
        name,pin=spec.split('==')
        if version(name)!=pin:
            raise SystemExit(f'Expected {spec}, found {version(name)}')
    with tempfile.TemporaryDirectory() as tmp:
        base=Path(tmp)/'build'
        # Copy inputs only, so a skipped output cannot pass by inheritance.
        for folder in ['tests','functions','scripts','config']:
            shutil.copytree(ROOT/folder,base/folder)
        shutil.copyfile(ROOT/'VERSION',base/'VERSION')
        for folder in ['diagnostics','outputs','figures']:
            (base/folder).mkdir()
        commands=[s.split()[-1] for s in (ROOT/'BUILD.md').read_text().splitlines()
                  if s.startswith(('    python tests/','    python scripts/'))]
        for folder,pattern in [('tests','check_*.py'),('scripts','make_*.py')]:
            for p in (ROOT/folder).glob(pattern):
                if commands.count(str(p.relative_to(ROOT)))!=1:
                    raise SystemExit(f'Check BUILD.md entry for {p.name}')
        if 'scripts/explore_flrw.py' not in commands:
            raise SystemExit('Missing P1 generation step')
        commands.append('tests/audit_long_interval.py')
        for path in commands:
            print(path,flush=True)
            subprocess.run([sys.executable,path],cwd=base,check=True,
                           env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1'))
        count=0
        for folder in ['diagnostics','outputs','figures']:
            for p in (ROOT/folder).rglob('*'):
                if not p.is_file(): continue
                rel=p.relative_to(ROOT)
                if not (base/rel).is_file():
                    raise SystemExit(f'Missing output: {rel}')
                if p.read_bytes()!=(base/rel).read_bytes():
                    raise SystemExit(f'Different output: {rel}')
                count+=1
        print(f'{count} outputs matched byte for byte')
if __name__=='__main__':
    main()
