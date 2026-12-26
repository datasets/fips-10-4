#!/usr/bin/env python3
import urllib.request
from pathlib import Path
import os
import csv
import re

SOURCE_URL = 'http://efele.net/maps/fips-10/data/fips-414.txt'


def retrieve(source_url):
    request = urllib.request.Request(source_url, headers={
        'User-Agent': 'datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)'})
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read()
    if not body.startswith(b'AA00_') or b'BU52_' not in body:
        raise ValueError('Source is not the expected FIPS 10-4 table')
    temporary = Path('archive/data.txt.tmp')
    temporary.write_bytes(body)
    os.replace(temporary, 'archive/data.txt')

def parse():
    # code_first_last_type_localtypes..._name_translation_alternative: each code has one
    # official name, sometimes followed by an English or an older spelling.
    pattern = re.compile(r'^(\w{4})_414_414_([^_]*)_([^_]*)_([^_]*)_([^_]*)_([^_]+)_([^_]*)_([^_]*)$')

    rows = []
    for line in Path('archive/data.txt').read_text(encoding='utf-8').splitlines():
        match = pattern.match(line.rstrip())
        if not match:
            raise ValueError(f'Unexpected line in the source: {line!r}')
        code, *types, name, english, alternative = match.groups()
        division = ' '.join(t for t in types if t).replace(',', '')
        others = [n for n in dict.fromkeys([english, alternative]) if n and n != name]
        if others:
            name = f"{name} ({'; '.join(others)})"
        # Upstream typo: USGS FIPS lookup identifies BU52 as Razgrad, BU53 as Ruse.
        # https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/country_codes.php?country_code=BU
        if code == 'BU52':
            if division != 'province oblast' or name not in {'Ruse', 'Razgrad'}:
                raise ValueError(f'BU52 source changed; review correction: {division!r}, {name!r}')
            name = 'Razgrad'
        rows.append([code, division, name])

    with open('data/data.csv.tmp', 'w', encoding='utf-8', newline='') as destination:
        writer = csv.writer(destination)
        writer.writerow(['region_code', 'region_division', 'region_name'])
        writer.writerows(rows)
    os.replace('data/data.csv.tmp', 'data/data.csv')

if __name__ == "__main__":
    retrieve(SOURCE_URL)
    parse()
