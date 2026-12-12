"""Check the packaged review artifacts and reproduce the archived comparisons."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CURRENT = ROOT / 'current'
SVCOMP = CURRENT / 'external_e7a/svcomp2026'
INDEPENDENT = SVCOMP / 'independent'


def file_hash(path):
    with path.open('rb') as stream:
        return sha256(stream.read()).hexdigest()


def check_manifest():
    paths = set()
    for line in (ROOT / 'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest, name = line.split('  ', 1)
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT) or path in paths or file_hash(path) != digest:
            raise ValueError(f'Unverified package member: {name}')
        paths.add(path)
    expected = {p.resolve() for p in ROOT.rglob('*') if p.is_file() and '.venv' not in p.parts
                and '__pycache__' not in p.parts and p.name != 'SHA256SUMS.txt'}
    if paths != expected:
        raise ValueError('Files on disk differ from the review package manifest')
    print(f'Package integrity verified for {len(paths)} files.', flush=True)


def python(relative, *args):
    script = CURRENT / relative
    env = os.environ.copy()
    env.pop('PYTHONPATH', None)
    env['PYTHONNOUSERSITE'] = '1'
    env['MPLBACKEND'] = 'Agg'
    env['OMP_NUM_THREADS'] = '1'
    env['OPENBLAS_NUM_THREADS'] = '1'
    subprocess.run([sys.executable, '-B', str(script), *map(str, args)], cwd=CURRENT, env=env, check=True)


def replay_and_check(script, dirpath, filenames, volatile=()):
    paths = [dirpath / file for file in filenames]
    before = {p: p.read_bytes() for p in paths}
    try:
        python(script)
        changed = [p.name for p in paths if p.name not in volatile and p.read_bytes() != before[p]]
        if changed:
            raise ValueError(f'Regenerated files differ from the archive: {changed}')
        if 'run_manifest.json' in volatile:
            source = dirpath / 'run_manifest.json'
            snapshots = [json.loads(item) for item in (before[source], source.read_bytes())]
            for snapshot in snapshots:
                del snapshot['score_generated_at_utc']
            if snapshots[0] != snapshots[1]:
                raise ValueError('SV-COMP metadata or metrics differ from the archived run')
    finally:
        for p, data in before.items():
            if not p.exists() or p.read_bytes() != data:
                p.write_bytes(data)
    print(f'{dirpath.name}: archived output checks passed.', flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='also regenerate the original SV-COMP folds and full Juliet holds')
    parser.add_argument('--manifest-only', action='store_true', help='verify files without loading replay dependencies')
    options = parser.parse_args()
    check_manifest()
    if options.manifest_only:
        return
    print(f'Python {sys.version.split()[0]} on {sys.platform}', flush=True)
    python('run_alert_replay.py', 'verify-juliet', ROOT / 'inputs/juliet-replay-data.zip')
    if options.full:
        replay_and_check('run_full_pool_check.py', CURRENT / 'supplemental',
                         ('full_pool_cwe_check.json',))
        replay_and_check('external_e7a/svcomp2026/run_svcomp_replay.py', SVCOMP,
                         ('replay_results.jsonl', 'task_scores_and_observations.jsonl',
                          'run_manifest.json', 'tie_sensitivity.jsonl'), volatile=('run_manifest.json',))
    replay_and_check('external_e7a/svcomp2026/independent/run_independent_replay.py',
                     INDEPENDENT, ('source_audit.json', 'replay.jsonl', 'scores.jsonl'))
    python('check_overview.py')
    python('verify_manuscript_results.py')
    check_manifest()
    print('Offline replay and manuscript table verification passed.', flush=True)


if __name__ == '__main__':
    main()

