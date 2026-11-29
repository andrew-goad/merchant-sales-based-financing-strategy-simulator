"""Assemble the public MSBF Pages artifact and check its approved edition."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def files_at(folder):
    return {p.relative_to(folder).as_posix(): p for p in sorted(folder.rglob('*')) if p.is_file()}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='Empty directory outside the repository')
    output = parser.parse_args().output.resolve()
    repo = Path(__file__).resolve().parents[1]
    if output.is_relative_to(repo) or output.exists() and any(output.iterdir()):
        parser.error('Choose an empty output directory outside the checkout.')
    current = files_at(repo / 'decision-workbench')
    original = files_at(repo / 'research-site')
    approved = json.loads((repo / 'tools/decision_pages_sha256.json').read_text(encoding='utf-8'))
    sources = dict(original)  # Preserve historical direct asset and guide URLs at the root.
    sources.update({'archive/' + rel: path for rel, path in original.items()})
    for rel, path in current.items():
        if rel in original and rel != 'index.html' and digest(path) != digest(original[rel]):
            raise SystemExit(f'Conflicting historical asset: {rel}')
        sources[rel] = path
    receipt = {rel: digest(path) for rel, path in sources.items()}
    if receipt != approved:
        differences = sorted(rel for rel in set(receipt) | set(approved) if receipt.get(rel) != approved.get(rel))
        raise SystemExit('Pages inputs disagree with approved edition: ' + ', '.join(differences))
    output.mkdir(parents=True, exist_ok=True)
    for rel,path in sources.items():
        target=output / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path,target)
    hidden = sum(any(part.startswith('.') for part in Path(name).parts) for name in receipt)
    print(f'Verified {len(receipt)} staged files. The Pages upload includes {len(receipt)-hidden} files and omits {hidden} dotfiles.')
if __name__ == '__main__':
    main()
