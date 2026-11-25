# Data dictionary

## jp-food-composition-2023-8th-edition.csv

2538 rows (one per food), 57 columns.

| # | column | notes |
| --- | --- | --- |
| 0 | `食品群` | MEXT food group number (01 穀類 … 18 調理済み流通食品類) |
| 1 | `食品番号` | 5-digit MEXT item number, stable across editions |
| 2 | `食品名` | official name as printed by MEXT; full-width spaces kept |
| 3 | `廃棄率（%）` | inedible portion, % of the purchased weight |
| 4 | `エネルギー（kJ）` | energy in kJ as published |
| 5 | `エネルギー（kcal）` | energy in kcal (not converted by us) |
| 6 | `水分（g）` |  |
| 7 | `アミノ酸組成によるたんぱく質（g）` |  |
| 8 | `たんぱく質（g）` |  |
| 9 | `脂肪酸のトリアシルグリセロール当量（g）` |  |
| 10 | `コレステロール（mg）` |  |
| 11 | `脂質（g）` |  |
| 12 | `利用可能炭水化物（単糖当量）（g）` |  |
| 13 | `利用可能炭水化物（質量計）（g）` |  |
| 14 | `差引き法による利用可能炭水化物（g）` |  |
| 15 | `食物繊維総量（g）` |  |
| 16 | `糖アルコール（g）` |  |
| 17 | `炭水化物（g）` |  |
| 18 | `有機酸（g）` |  |
| 19 | `灰分（g）` |  |
| 20 | `ナトリウム（mg）` |  |
| 21 | `カリウム（mg）` |  |
| 22 | `カルシウム（mg）` |  |
| 23 | `マグネシウム（mg）` |  |
| 24 | `リン（mg）` |  |
| 25 | `鉄（mg）` |  |
| 26 | `亜鉛（mg）` |  |
| 27 | `銅（mg）` |  |
| 28 | `マンガン（mg）` |  |
| 29 | `ヨウ素（µg）` |  |
| 30 | `セレン（µg）` |  |
| 31 | `クロム（µg）` |  |
| 32 | `モリブデン（µg）` |  |
| 33 | `レチノール（µg）` |  |
| 34 | `α-カロテン（µg）` |  |
| 35 | `β-カロテン（µg）` |  |
| 36 | `β-クリプトキサンチン（µg）` |  |
| 37 | `β-カロテン当量（µg）` |  |
| 38 | `レチノール活性当量（µg）` |  |
| 39 | `ビタミンD（µg）` |  |
| 40 | `α-トコフェロール（mg）` |  |
| 41 | `β-トコフェロール（mg）` |  |
| 42 | `γ-トコフェロール（mg）` |  |
| 43 | `δ-トコフェロール（mg）` |  |
| 44 | `ビタミンK（µg）` |  |
| 45 | `ビタミンB1（mg）` |  |
| 46 | `ビタミンB2（mg）` |  |
| 47 | `ナイアシン（mg）` |  |
| 48 | `ナイアシン当量（mg）` |  |
| 49 | `ビタミンB6（mg）` |  |
| 50 | `ビタミンB12（µg）` |  |
| 51 | `葉酸（µg）` |  |
| 52 | `パントテン酸（mg）` |  |
| 53 | `ビオチン（µg）` |  |
| 54 | `ビタミンC（mg）` |  |
| 55 | `アルコール（g）` |  |
| 56 | `食塩相当量（g）` | salt equivalent = sodium × 2.54 / 1000, as published |

Cell notation: number = published value, `(11.3)` = estimate, `Tr` = trace (not zero),
empty = not measured. Columns with no value at all were dropped.

## japan-prefectures-population-aging-density.csv

47 rows (one per prefecture), 8 columns.

| # | column | notes |
| --- | --- | --- |
| 0 | `都道府県コード` | JIS X 0401 prefecture code, 01–47 |
| 1 | `都道府県` | prefecture name in Japanese |
| 2 | `人口（千人）` | population as published (thousands) |
| 3 | `高齢化率（%）` | share of people aged 65+, computed from the published thousands |
| 4 | `人口密度（人/km2）` | computed here: population in persons ÷ area in km² |
| 5 | `面積（km2）` | 国土地理院 area, 2026-07-01 |
| 6 | `人口（人換算）（人）` | population × 1,000, so you do not have to convert |
| 7 | `基準日` | reference date per indicator (pop / aging / area differ) |

## Upstream files and checksums

| dataset | file | sha256 |
| --- | --- | --- |
| food composition | `20260327-mxt_kagsei-mext-000029402_02.xlsx` | see `docs/upstream.json` |
| errata | `20260327-mxt_kagsei-mext-000029402_03.xlsx` | see `docs/upstream.json` |

`docs/upstream.json` is generated from the site data files and records the exact
hash of every workbook the values came from.
