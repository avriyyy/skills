"""Copy shared resources from uniflow-web into standalone distributions."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / 'uniflow-web'
GUIDES = {
    'plan': 'discovery questions planning',
    'style': 'questions visual-direction foundations icons ui-quality ux web',
    'webframe': 'architecture',
    'critic': 'questions critic critic-report ux',
    'verify': 'verification',
    'deploy': 'delivery services',
}
# Standalone workflows own their playbooks and scripts. Only writing rules are shared.
STANDALONE = ('vela',)


def resources(key):
    for guide in ["writing", *GUIDES.get(key, '').split()]:
        yield WEB / 'references' / (guide + '.md')
    if key in ('plan', 'critic'):
        folder = 'planning' if key == 'plan' else 'critic'
        yield from (WEB / 'assets' / folder).glob('*')
    if key == 'critic':
        yield WEB / 'scripts/check-critic.py'
    if key == 'style':
        yield WEB / 'scripts/build-icons.py'
    if key in ('style', 'verify'):
        for file in (WEB / 'assets').rglob('*'):
            group = file.relative_to(WEB / 'assets').parts[0]
            if group in ('planning', 'critic'):
                continue
            if file.is_file() and (group == 'verification') == (key == 'verify'):
                yield file


def sync(check):
    errors = []
    for key in (*GUIDES, *STANDALONE):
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
        if key in STANDALONE:
            continue
        for folder in ['assets', 'scripts', 'references']:
            for file in (dest / folder).rglob('*'):
                if file.is_file() and file.relative_to(dest) not in expected:
                    errors.append(f'Review stale resource: {file}')
    for skill in [WEB, *(ROOT / ('uniflow-' + k) for k in (*GUIDES, *STANDALONE))]:
        if skill.name not in ('uniflow-web', 'uniflow-deploy') and (skill / 'references/services.md').exists():
            errors.append(f'Unexpected account setup guide: {skill}')
        for doc in skill.rglob('*.md'):
            content = doc.read_text()
            if re.search(r'[\u2013\u2014]', content):
                errors.append(f'Use ASCII hyphens in skill prose: {doc}')
            if re.search(r'https?://mcp\.', content, re.I):
                errors.append(f'Link to the provider setup guide instead of a direct MCP host: {doc}')
            for link in re.findall(r'\]\(([^)]+)\)', content):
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
