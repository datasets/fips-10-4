# BU52 correction evidence

Checked 10 December 2026 against the [USGS Bird Banding Laboratory lookup for Bulgaria](https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/country_codes.php?country_code=BU). Country FIPS code is BU. The government page’s Bulgaria subdivision table shows these exact rows:

```text
52 Razgrad 024 BG-17
53 Ruse 024 BG-18
```

The columns are state FIPS code, state name, region code and ISO subdivision code. The source mirror and its unchanged `archive/data.txt` instead label both BU52 and BU53 Ruse. Only BU52 is corrected in the CSV; the parser accepts the known erroneous name or an already-correct Razgrad and rejects unexpected values for review.

Access record: the web search tool returned the USGS page’s indexed table on 10 December 2026, reporting its crawl as two weeks earlier. An initial web open returned the page text; subsequent direct HTTP requests returned 403 and a later web open was inaccessible. A fresh exact-domain search still returned the two rows above. This file is a transcribed source excerpt, not a saved HTTP response or proof of a successful direct download. Reviewer query: `site.pwrc.usgs.gov/BBL/Bander_Portal/login/country_codes.php "52 Razgrad" "53 Ruse"`.

The mirror text was downloaded anew from http://efele.net/maps/fips-10/data/fips-414.txt and matched the pre-repair archive byte for byte (SHA256 `8bdf6e8c0008f0b11d9c533e190a1d3a715808f0d7acb47023d748b912aa5596`). The archive is not modified to conceal the upstream typo. HTTPS on that mirror failed its TLS handshake during this check; the original working HTTP endpoint is retained.

The package’s PDDL 1.0 dedication covers the maintainers’ factual-code compilation. Eric Muller’s source-page waiver is retained with its third-party-rights qualification in the README; no separate source-file licence is invented.
