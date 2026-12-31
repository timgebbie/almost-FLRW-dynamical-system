"""Preflight for the current project identity. No network or third-party imports."""
import argparse
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
NUMBER = r'(?:0|[1-9][0-9]*)'
CORE = rf'{NUMBER}\.{NUMBER}\.{NUMBER}'
# Keep these review points independent of the regenerated file manifest.
# Revise after a recorded maintainer decision, never by automatic regeneration.
OBJECTIVE = 'ea39621b324b246b2119007e90c804316d120b8899c6a8e65f7e54d732e7cbec'
CONVENTION = '030d25ec4bc765bc74ad36f859fe96a8a6354d0beb96cd0fd994fc5b424ff482'
PRIORITY = '**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.'
MILESTONE = '**Milestone** A single phase-space representation of the stability argument.'
LIVE = ('PROJECT-PLAN.md', 'NEXT.md', 'README.md', 'VERSION_POLICY.md', 'AUDIT.md')
HEADINGS = {
    'README.md': '**Tim Gebbie · University of Cape Town · v',
    'NEXT.md': '**v',
    'CHANGELOG.md': '## v',
    'PROJECT-PLAN.md': '**Version:** v',
    'VERSION_POLICY.md': '**Status:** v',
    'AUDIT.md': '# Almost-FLRW dynamical systems · v',
    'config/CONFIGURATION-POLICY.md': '# Configuration policy — v',
    'diagnostics/P1-checks.txt': 'AlmostFLRW-DS v',
}


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def identity(version, handoff):
    match = re.fullmatch(rf'({CORE})(-rc\.[1-9][0-9]*)?', version)
    require(match, 'Use X.Y.Z, with an optional final candidate only')
    targets = re.findall(r'^Final candidate for tag (.*)$', handoff, re.M)
    expected = ['v'+match[1]] if match[2] else []
    require(targets == expected, 'Candidate and intended release tag disagree')


def protected(text, start, end, digest):
    body = text.split(start, 1)[-1].split(end, 1)[0].strip()
    require(text.count(start) == 1 and sha256(body.encode()).hexdigest() == digest,
            'Review the recorded decision before changing '+start)


def validate(files):
    v = files['VERSION'].removesuffix('\n')
    identity(v, files['NEXT.md'])
    for path, prefix in HEADINGS.items():
        line = next((s for s in files[path].splitlines() if s.startswith(prefix)), '')
        require(line[len(prefix):].split(' ')[0] == v, 'Current version mismatch in '+path)
    require(re.findall(r'^version: "([^"]+)"$', files['CITATION.cff'], re.M) == [v],
            'Citation version mismatch')
    policy = files['VERSION_POLICY.md']
    require(re.findall(r'^\*\*Version identifier:\*\* `([^`]+)`$', policy, re.M) == [v],
            'Policy version mismatch')
    protected(policy, '### 2.4 Release candidates', '### 2.5', CONVENTION)
    protected(files['PROJECT-PLAN.md'], '## Scientific objective', '## Current situation', OBJECTIVE)
    status = next((s for s in files['PROJECT-PLAN.md'].splitlines()
                   if s.startswith('**Review** ')), '')
    require(status, 'Missing checkpoint status')
    for name in LIVE:
        # A maintenance review can retain the preceding scientific status.
        # An identical historical entry must not fill a missing current field.
        current_text = files[name]
        if name == 'AUDIT.md':
            sections = re.split(r'^## ', current_text, maxsplit=2, flags=re.M)
            require(len(sections) >= 2, 'Missing current audit section')
            current_text = sections[0] + sections[1]
        for record in (PRIORITY, MILESTONE, status):
            prefix = record.split(' ', 1)[0]+' '
            live = next((s for s in current_text.splitlines() if s.startswith(prefix)), '')
            require(live == record, 'Scope or review mismatch in '+name)
    plan = files['PROJECT-PLAN.md']
    roadmap = plan.partition('### Version roadmap\n')[2].partition('\n## ')[0]
    rows = re.findall(r'^\| v([^ ]+) · ([^|]+?) \|', roadmap, re.M)
    numbers = [number for number, _ in rows]
    require(len(set(numbers)) == len(numbers), 'Duplicate roadmap number')
    require([number for number, label in rows if label != 'proposed'][-1:] == [v],
            'Current checkpoint must be the latest opened roadmap entry')
    labels = [label for number, label in rows if number == v]
    require(len(labels) == 1 and status.split('.')[0].endswith(' '+labels[0]),
            'Current version or review status missing from roadmap')
    current = tuple(map(int, v.split('-')[0].split('.')))
    for number, label in rows:
        if label == 'proposed':
            require(re.fullmatch(CORE, number) and
                    tuple(map(int, number.split('.'))) > current,
                    'Proposals must be later three-part versions')
    summary = status.split('**Review** ')[1].split('.')[0]
    for name in ('CHANGELOG.md', 'NEXT.md', 'PROJECT-PLAN.md'):
        line = next(s for s in files[name].splitlines() if s.startswith(HEADINGS[name]))
        require(summary in line, 'Review heading mismatch in '+name)
    return v


def self_test(files):
    identity('2.0.0-rc.1', 'Final candidate for tag v2.0.0')
    invalid = [(v, '') for v in ('2.0.0-dev.1', '1.1.0.9', '1.1.0+local', '01.1.0',
                                  '1.1.0-rc.0', '1.1.0-rc.1')]
    invalid += [('1.1.0-rc.1', 'Final candidate for tag v1.2.0'),
                ('2.0.0', 'Final candidate for tag v2.0.0')]
    for ver, handoff in invalid:
        try:
            identity(ver, handoff)
        except ValueError:
            continue
        raise RuntimeError('Accepted invalid version or candidate state '+ver)
    audit = files['AUDIT.md']
    try:
        validate({**files, 'AUDIT.md': '**Review** stale record\n'+audit})
    except ValueError:
        pass
    else:
        raise RuntimeError('An old audit entry masked a stale current review')
    for path, token in [('CITATION.cff', '\nversion:'), ('NEXT.md', MILESTONE),
                        ('PROJECT-PLAN.md', '### Version roadmap'),
                        ('README.md', PRIORITY), ('PROJECT-PLAN.md', '## Scientific objective'),
                        ('VERSION_POLICY.md', '### 2.4 Release candidates'),
                        ('AUDIT.md', PRIORITY), ('AUDIT.md', MILESTONE),
                        ('AUDIT.md', '**Review** '), ('CHANGELOG.md', '## v')]:
        try:
            validate({**files, path: files[path].replace(token, 'changed', 1)})
        except ValueError:
            continue
        raise RuntimeError('Accepted unexpected change to '+path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    files = {p: (ROOT/p).read_text(encoding='utf-8')
             for p in (*HEADINGS, 'VERSION', 'CITATION.cff')}
    try:
        current = validate(files)
        if args.self_test:
            self_test(files)
    except ValueError as error:
        raise SystemExit(str(error)) from error
    print('Project version and scope checked at v'+current)
