"""Verify the snapshot, then regenerate every reference output from inputs alone."""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ('diagnostics', 'outputs', 'figures')


def verify():
    entries = set()
    for line in (ROOT / 'FILE-MANIFEST-SHA256.txt').read_text().splitlines():
        digest, name = line.split('  ', 1)
        path = ROOT / name
        if not path.resolve().is_relative_to(ROOT) or name in entries:
            raise SystemExit(f'Invalid manifest entry: {name}')
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise SystemExit(f'Checksum mismatch: {name}')
        entries.add(name)
    expected = {name for name in entries if name.split('/')[0] in OUTPUTS}
    if len(expected) != 156:
        raise SystemExit('This reference set requires 156 outputs')
    return expected


def commands():
    checks = sorted((ROOT / 'tests').glob('check_*.py'))
    plots = sorted((ROOT / 'scripts').glob('make_*.py'))
    if len(checks) != 28 or len(plots) != 25:
        raise SystemExit('Unexpected check or figure inventory')
    paths = checks + [ROOT / 'scripts/explore_flrw.py'] + plots
    paths += [ROOT / 'tests/audit_long_interval.py', ROOT / 'tests/audit_embedding.py']
    return [path.relative_to(ROOT) for path in paths]


def main():
    subprocess.run([sys.executable, str(ROOT / 'scripts/check_control.py'), '--self-test'],
                   cwd=ROOT, check=True)
    expected = verify()
    print('Python', sys.version.split()[0], flush=True)
    if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit('The verification scripts require assertions enabled')
    for spec in (ROOT / 'requirements-lock.txt').read_text().splitlines():
        name, pin = spec.split('==')
        if version(name) != pin:
            raise SystemExit(f'Expected {spec}, found {version(name)}')
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / 'build'
        for folder in ['tests', 'functions', 'scripts', 'config']:
            shutil.copytree(ROOT / folder, base / folder)
        shutil.copyfile(ROOT / 'VERSION', base / 'VERSION')
        for folder in OUTPUTS:
            (base / folder).mkdir()
        env = dict(os.environ, OPENBLAS_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1',
                   MPLCONFIGDIR=str(Path(tmp) / 'mpl'))
        for path in commands():
            print(path, flush=True)
            subprocess.run([sys.executable, str(path)], cwd=base, check=True, env=env)
        actual = {p.relative_to(base).as_posix() for folder in OUTPUTS
                  for p in (base / folder).rglob('*') if p.is_file()}
        if expected != actual:
            raise SystemExit(f'Output inventory mismatch: {sorted(expected ^ actual)}')
        different = [p for p in sorted(expected)
                     if (ROOT / p).read_bytes() != (base / p).read_bytes()]
        if different:
            raise SystemExit(f'Non-identical files: {different}')
        subprocess.run([sys.executable, str(ROOT/'scripts/verify_projection.py')],
                       cwd=ROOT, check=True)
        print(f'{len(expected)} outputs matched byte for byte')


if __name__ == '__main__':
    main()
