# Additional data: holidays in Schleswig-Holstein

Two small date lists, added for decision D8 (see `DECISIONS.md`). Both cover 2012 to summer 2019, i.e. the training period, the Kaggle test year and enough history for "same time last year" comparisons. Holidays are fixed long in advance, so they are inside the known-in-advance boundary (canvas block 6).

## `school_holidays_sh.csv`

One row per school holiday period in Schleswig-Holstein (first and last holiday day, both included).

| Column | Meaning |
|---|---|
| `school_year` | School year, e.g. `2017/18` |
| `holiday` | Autumn, Christmas, Easter, Ascension bridge day, Summer |
| `start`, `end` | First and last day of the holidays (`YYYY-MM-DD`) |

**Source:** Kultusministerkonferenz (KMK), "Ferien im Schuljahr …", one PDF per school year 2011/12 – 2018/19, row "Schleswig-Holstein", from the [KMK archive of holiday dates](https://www.kmk.org/service/ferien/archiv-der-ferientermine.html) (downloaded 2026-11-29). Typed by hand from the PDFs; check any row against its PDF.

Notes: SH has no winter holidays. The "Ascension bridge day" is the Friday after Ascension Day. Special rules for the North Frisian islands and Helgoland do not apply to Kiel.

## `public_holidays_sh.csv`

One row per statutory public holiday in Schleswig-Holstein.

| Column | Meaning |
|---|---|
| `date` | Date (`YYYY-MM-DD`) |
| `holiday` | Name of the holiday |

**Source:** the holidays listed in the Schleswig-Holstein Sonn- und Feiertagsgesetz (§ 2): New Year, Good Friday, Easter Monday, 1 May, Ascension Day, Whit Monday, 3 October, 25 and 26 December; Reformation Day (31 October) since 2018, plus the one-off nationwide holiday on 31 October 2017. Movable dates are computed from Easter Sunday (Good Friday −2 days, Easter Monday +1, Ascension +39, Whit Monday +50).

**Finding (2026-11-29):** the bakery has no sales on New Year, Good Friday, Christmas, Boxing Day and 31 Oct 2017, and on 4 of 5 Labour Days; it has sales on every Easter Monday, Ascension Day and German Unity Day and on 4 of 5 Whit Mondays. A public holiday does not mean the shop is closed.
