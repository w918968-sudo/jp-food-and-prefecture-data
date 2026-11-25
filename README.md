# Japan food composition & prefecture statistics — clean CSV

Two tidy CSV datasets built from Japanese government publications, plus the field
definitions needed to use them without misreading a single cell.

| File | Rows | Cols | Source | As of |
| --- | --- | --- | --- | --- |
| `data/jp-food-composition-2023-8th-edition.csv` | 2,538 | 58 | 日本食品標準成分表（八訂）増補2023年 — MEXT | errata 2026-03-27 applied |
| `data/japan-prefectures-population-aging-density.csv` | 47 | 8 | 人口推計 / 国土地理院 面積 — 総務省統計局 | pop & aging 2024-10-01, area 2026-07-01 |

Both are UTF-8, comma separated, one row per food / prefecture, no merged cells, no
footnotes embedded in numbers.

## Why this exists

The upstream files ship as Excel workbooks with merged headers, `Tr` / `－` / `(推定値)`
notation, and multi-row units. That makes them awkward to load, so most people re-type a
subset and lose the meaning of a cell — `Tr` is **not** zero, `(1.2)` is an estimate, `－`
is "not measured".

These CSVs keep the source notation but make each cell unambiguous:

| Cell | Meaning |
| --- | --- |
| `184` | measured / published value |
| `(11.3)` | estimate — the parenthesis is the MEXT convention, kept on purpose |
| `Tr` | trace: present but below the reporting threshold. **Do not treat as 0** |
| *(empty)* | not measured (`－` in the source) |

Column headers carry units, e.g. `エネルギー（kcal）`, `カリウム（mg）`, `食塩相当量（g）`.

## Provenance

**Food composition** — 文部科学省「日本食品標準成分表（八訂）増補2023年」, workbook
`20260327-mxt_kagsei-mext-000029402_02.xlsx`, retrieved 2026-11-09, with the
2026-03-27 errata applied (62 corrections). 2,538 foods, 58 columns.

**Prefectures** — 総務省統計局「人口推計（2024年10月1日現在）」for population and the
65+ share, 国土地理院 for area. Population is published in thousands; the
`人口（人換算）（人）` column is the same number multiplied by 1,000 and is provided so nobody
has to guess. `人口密度（人/km2）` is computed here as people ÷ area, not copied from a table.

Per-column definitions and the exact derivation of every computed column:
[`DATA-DICTIONARY.md`](DATA-DICTIONARY.md).

## Attribution terms

* MEXT states that the composition tables may be used commercially and that the numeric
  data are not subject to copyright. Their conditions are: cite the source, state that the
  values were processed, and do not imply the material is a government publication of your
  own.
* e-Stat / 総務省 content follows 政府標準利用規約（第2.0版）, compatible with CC BY 4.0.

This repository's arrangement, headers, and documentation are released under
[CC BY 4.0](LICENSE). If you use the data in a product, cite both the original publisher
and this repository (see below).

## Citation

```
文部科学省「日本食品標準成分表（八訂）増補2023年」/ 総務省統計局「人口推計」
arranged as CSV by shokuhin-seibun.cc and toukei-data.cc, retrieved 2026-11-25
```

## Where these numbers come from / are used

* 食品成分ナビ — <https://shokuhin-seibun.cc/> — per-food pages, nutrient rankings, portion
  conversion (1 パック / 1 個 あたり), comparison pages.
* 都道府県データ — <https://toukei-data.cc/> — prefecture pages by indicator, 47-way
  rankings, and side-by-side comparisons.

Both sites show the same values with the same notation, a dated retrieval note, and a
"what we did not measure" section.

## Rebuilding

```
python build_datasets.py
```

`build_datasets.py` reads the site data files (same values that the pages render) and
writes both CSVs. It does not download anything; the upstream workbooks and their sha256
are recorded in `DATA-DICTIONARY.md`.

## 日本語メモ

* 数値は公表値のまま。丸め直しはしていません。`Tr` は微量（0 ではない）、`( )` は推定値、
  空欄は「データなし」です。
* 人口密度は「人口 ÷ 面積」を当方で計算した値、人口の「人換算」列は千人単位の公表値を
  1,000 倍しただけの値です。
* 出典は文部科学省および総務省統計局・国土地理院。加工したうえで掲載しています。
