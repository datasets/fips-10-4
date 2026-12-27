<a className="gh-badge" href="https://datahub.io/core/fips-10-4"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

In old US government country codes, CH was China, not Switzerland, and AU was Austria, not Australia. Britain has the most divisions on the list: 229. FIPS 10-4 gave two-letter codes to 269 countries and territories and four-character codes to about 3,900 of their divisions; the US government withdrew it in 2008.

FIPS 10-4 is a legacy standard, [withdrawn by NIST in 2008](https://www.govinfo.gov/content/pkg/FR-2008-09-02/html/E8-20138.htm). This package preserves its historical codes; the monthly refresh checks the source mirror and does not make these current administrative codes.

## Data

FIPS publication 10-4: COUNTRIES, DEPENDENCIES, AREAS OF SPECIAL SOVEREIGNTY, AND THEIR PRINCIPAL ADMINISTRATIVE DIVISIONS

Comes from [efele.net](http://efele.net/maps/fips-10/data/)  
 
Source url: http://efele.net/maps/fips-10/data/fips-414.txt  
Output csv file: `data/data.csv`

### Data format

```
region code,region division,region name
AA00,country,ARUBA
AC00,country,ANTIGUA AND BARBUDA
AC01,dependency,Barbuda
AC03,parish,Saint George
```

* `region_code` - FIPS 10-4 code
* `region_division` - kind of division: the English word, then the local one where the standard gives it, for example `province velayat`
* `region_name` - name of the region. An English or alternative spelling that the standard also lists follows in brackets, for example `Nord (North)`. Until December 2026, 85 of these were run together (`Nord North`), and commas inside names were lost.
 
### Documented correction

`BU52` is Razgrad province, Bulgaria; `BU53` is Ruse. The source mirror labels both Ruse. The build corrects only the known `BU52` typo, using the [USGS Bird Banding Laboratory FIPS lookup for Bulgaria](https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/country_codes.php?country_code=BU), checked on 10 December 2026: state code `52` is Razgrad (`BG-17`) and `53` is Ruse (`BG-18`). The raw mirror text in `archive/data.txt` is kept unchanged. An unexpected future name or division for `BU52` stops the build for review.

## Preparation
 
If you want to update this data, you will need git and python3 installed to run processing script.

``` bash
python3 scripts/process.py
python3 -m unittest discover -s scripts
```

## Automation
Up-to-date (auto-updates every month) fips-10-4 dataset could be found on the datahub.io: https://datahub.io/core/fips-10-4

## License

The maintainers dedicate their factual-code compilation under [PDDL 1.0](https://opendatacommons.org/licenses/pddl/1-0/). This is the compilation’s licence, not a claim that the source publisher licensed every underlying file under PDDL. The material consists of factual government identifiers and region names; the USGS correction is a government factual lookup.

The [source mirror](http://efele.net/maps/fips-10/) carries Eric Muller’s waiver below, which applies to his page and explicitly leaves any third-party rights unaffected. We preserve that qualification and do not infer a licence for unrelated source material. The raw mirror text is retained unchanged. [Correction evidence](docs/bu52-correction.md) records the primary-source excerpt and access limitations.

Author:
eric.muller at efele.net

*To the extent possible under law, Eric Muller has waived all copyright and related or neighboring rights to this page. This work is published from the United States.
Note that this does not affect the rights other persons may have in those files. I am not qualified to determine whether such rights exist.*
