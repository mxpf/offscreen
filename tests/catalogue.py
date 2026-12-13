"""Check generated catalogue files without writing to the originals."""
from pathlib import Path
from shutil import copyfile
from subprocess import run
from sys import executable
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
scripts = ['scripts/sync-catalogue.py', 'scripts/sync-synopses.py']
outputs = ['index.html', 'programme.json', 'stations.json', 'assets/synopses.js']

with TemporaryDirectory() as directory:
    temp = Path(directory)
    for name in scripts + outputs + ['docs/film-catalogue.md', 'docs/late-night-talk.md']:
        (temp / name).parent.mkdir(parents=True, exist_ok=True)
        copyfile(root / name, temp / name)
    for script in scripts:
        run([executable, temp / script], check=True)
    for name in outputs:
        if (root / name).read_text(encoding='utf-8') != (temp / name).read_text(encoding='utf-8'):
            raise SystemExit(f'Catalogue drift in {name}. Regenerate from the editable sources.')

    bundle = temp / 'assets/synopses.js'
    original = bundle.read_bytes()
    (temp / 'docs/film-catalogue.md').write_text('', encoding='utf-8')
    failed = run([executable, temp / scripts[1]], capture_output=True)
    if not failed.returncode or b'Missing synopsis' not in failed.stderr or bundle.read_bytes() != original:
        raise SystemExit('Missing synopses must stop the build and preserve the previous bundle.')
