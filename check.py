"""Offline SRT quality checks. Times are in milliseconds."""
import argparse
import re
import sys
import unicodedata
from pathlib import Path

STAMP = r'(\d{2,}):([0-5]\d):([0-5]\d),(\d{3})'
SPAN = re.compile(STAMP + r'\s*-->\s*' + STAMP)


def millis(parts):
    h, m, s, ms = map(int, parts)
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def inspect(data, limit=12):
    data = data.lstrip('\ufeff').replace('\r\n', '\n').strip()
    if not data:
        yield 'EMPTY 파일이 비어 있습니다'
        return
    latest = -1
    previous = -1
    for n, block in enumerate(re.split(r'\n[ \t]*\n+', data), 1):
        lines = block.splitlines()
        match = SPAN.fullmatch(lines[1].strip()) if len(lines) > 1 else None
        if not match or not lines[0].strip().isdigit():
            yield f'{n} FORMAT 번호 또는 시간 형식 오류'
            continue
        start, end = millis(match.groups()[:4]), millis(match.groups()[4:])
        if end <= start:
            yield f'{n} TIME 종료 시각이 시작보다 늦어야 합니다'
            continue
        if start < previous:
            yield f'{n} ORDER 시작 시각 역순'
        elif start < latest:
            yield f'{n} OVERLAP 앞 자막과 겹침'
        previous, latest = start, max(latest, end)
        body = re.sub(r'<[^>]+>|\s+', '', ''.join(lines[2:]))
        speed = len(unicodedata.normalize('NFC', body)) * 1000 / (end - start)
        if not body:
            yield f'{n} TEXT 자막 없음'
        elif speed > limit:
            yield f'{n} SPEED 초당 {speed:.1f}자'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', type=Path)
    parser.add_argument('--cps', type=int, default=12)
    args = parser.parse_args()
    if args.cps < 1:
        parser.error('--cps must be positive')
    try:
        issues = list(inspect(args.file.read_text(encoding='utf-8-sig'), args.cps))
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    for issue in issues:
        print(issue)
    print(f'검토 항목 {len(issues)}건')
    return int(bool(issues))


if __name__ == '__main__':
    sys.exit(main())
