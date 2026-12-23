"""Check a CRITIC.md journey matrix, finding references and local evidence paths."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote


def review(path):
    text = path.read_text(encoding='utf-8')
    # Exclude archived runs and code samples from current-run counts.
    text = re.sub(r'<!-- critic:history -->.*', '', text, flags=re.S)
    text = re.sub(r'^```.*?^```[ \t]*$', '', text, flags=re.M | re.S)
    errors = []
    journeys = {}
    findings = {}
    for line in text.splitlines():
        row = re.match(r'^\s*\|\s*(J-\d{3,})\s*\|', line)
        if row:
            jid = row[1]
            if jid in journeys:
                errors.append(f'{jid}: duplicate journey')
            statuses = re.findall(r'\|\s*(PASS|FAIL|BLOCKED|UNTESTED)\s*(?=\|)', line)
            refs = set(re.findall(r'\bCR-\d{3,}\b', line))
            if len(statuses) != 1:
                errors.append(f'{jid}: expected one status cell')
                continue
            if statuses[0] == 'FAIL' and not refs:
                errors.append(f'{jid}: FAIL needs a finding')
            journeys[jid] = (statuses[0], refs)
    cards = re.split(r'^### (CR-\d{3,})\b', text, flags=re.M)
    for fid, section in zip(cards[1::2], cards[2::2]):
        if fid in findings:
            errors.append(f'{fid}: duplicate finding')
        body = re.split(r'^## ', section, maxsplit=1, flags=re.M)[0]
        if not re.search(r'\bS[0-3]\b', body):
            errors.append(f'{fid}: missing severity')
        findings[fid] = set(re.findall(r'\bJ-\d{3,}\b', body))
    if not journeys:
        errors.append('No current journeys. Include blocked or untested goals when known.')
    for jid, (_, refs) in journeys.items():
        for fid in refs:
            if jid not in findings.get(fid, set()):
                errors.append(f'{jid}: missing reciprocal link from {fid}')
    for fid, refs in findings.items():
        if not refs:
            errors.append(f'{fid}: missing journey')
        for jid in refs:
            if jid not in journeys or fid not in journeys[jid][1]:
                errors.append(f'{fid}: missing reciprocal link from {jid}')
    for link in re.findall(r'\]\((?:\./)?(critic-evidence/[^)]+)\)', text):
        file = (path.parent / unquote(link)).resolve()
        if not file.is_relative_to(path.parent.resolve()) or not file.is_file():
            errors.append(f'Missing or unsafe evidence path: {link}')
    print(f'{len(journeys)} journeys, {len(findings)} findings',
          dict(Counter(status for status, _ in journeys.values())))
    return errors


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('report', type=Path)
    errors = review(parser.parse_args().report)
    if errors:
        raise SystemExit('\n'.join(errors))
