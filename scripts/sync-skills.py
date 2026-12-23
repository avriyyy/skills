"""Copy shared resources from uniflow-web into standalone distributions."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / 'uniflow-web'
GUIDES = {
    'plan': 'discovery questions services planning',
    'style': 'questions visual-direction foundations icons ui-quality ux web',
    'webframe': 'architecture services',
    'verify': 'verification',
    'deploy': 'delivery services',
}


def resources(key):
    for guide in ["writing", *GUIDES[key].split()]:
        yield WEB / 'references' / (guide + '.md')
    if key == 'plan':
        yield from (WEB / 'assets/planning').glob('*')
    if key == 'style':
        yield WEB / 'scripts/build-icons.py'
    if key in ('style', 'verify'):
        for file in (WEB / 'assets').rglob('*'):
            if file.is_file() and 'planning' not in file.parts and ('verification' in file.parts) == (key == 'verify'):
                yield file


def sync(check):
    errors = []
    for key in GUIDES:
        dest = ROOT / ('uniflow-' + key)
        expected = {file.relative_to(WEB): file for file in resources(key)}
        for path, source in expected.items():
            target = dest / path
            if target.exists() and target.read_bytes() == source.read_bytes():
                continue
            if check:
                errors.append(f'Out of sync: {target}')
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
        for folder in ['assets', 'scripts', 'references']:
            for file in (dest / folder).rglob('*'):
                if file.is_file() and file.relative_to(dest) not in expected:
                    errors.append(f'Review stale resource: {file}')
    for skill in [WEB, *(ROOT / ('uniflow-' + k) for k in GUIDES)]:
        for doc in skill.rglob('*.md'):
            if re.search(r'[\u2013\u2014]', doc.read_text()):
                errors.append(f'Use ASCII hyphens in skill prose: {doc}')
            for link in re.findall(r'\]\(([^)]+)\)', doc.read_text()):
                if '://' in link:
                    continue
                path, _, anchor = link.partition('#')
                target = (doc.parent / path).resolve() if path else doc
                if not target.is_relative_to(skill) or not target.exists():
                    errors.append(f'Broken or external dependency: {doc} -> {link}')
                elif anchor:
                    headings = re.findall(r'^#+ (.+)$', target.read_text(), re.M)
                    if anchor not in [h.lower().replace(' ', '-') for h in headings]:
                        errors.append(f'Unknown heading: {doc} -> {link}')
    if errors:
        raise SystemExit('\n'.join(errors))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    sync(parser.parse_args().check)
