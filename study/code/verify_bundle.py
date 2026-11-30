"""Verify the delivered members without installing scientific packages."""
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
expected=json.loads((root/'CONTENTS_SHA256.json').read_text())
bad=[]
for name,wanted in expected.items():
    path=root/name
    if not path.is_file():bad.append(name);continue
    with path.open('rb') as stream:
        if hashlib.file_digest(stream,'sha256').hexdigest()!=wanted:bad.append(name)
print(f'{len(expected)-len(bad)}/{len(expected)} files match.')
if bad:raise SystemExit('Checksum mismatch: '+str(bad))
