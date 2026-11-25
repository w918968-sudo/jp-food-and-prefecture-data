"""Build the two public CSV datasets from the site data files.

Sources (both published by Japanese government bodies, redistributable with attribution):
  * 日本食品標準成分表（八訂）増補2023年 — MEXT
  * 人口推計 / 住民基本台帳人口移動報告 / 国土地理院 面積 — 総務省統計局・国土地理院

Run:
    python build_datasets.py
Outputs go to data/.
"""
from __future__ import annotations

import csv
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data"
PROJ = ROOT.parent

FOODS = PROJ / "17-shokuhin-seibun" / "src" / "data" / "foods.json"
STATS = PROJ / "18-toukei" / "src" / "data" / "stats.json"


def cell(v) -> str:
    """MEXT style: number, (number) for estimates, Tr for trace, empty for no data."""
    if not isinstance(v, dict):
        return ""
    if "t" in v:
        return "Tr" if v["t"] == "tr" else ""
    if "v" not in v or v["v"] is None:
        return ""
    num = v["v"]
    txt = f"{num:g}"
    return f"({txt})" if v.get("est") else txt


def build_foods() -> tuple[int, int]:
    doc = json.loads(FOODS.read_text(encoding="utf-8"))
    meta = doc["fields_meta"]
    # drop the two identifier columns that only make sense inside the site
    cols = [m for m in meta if m["key"] not in ("index_no",)]
    # drop columns that carry no value at all (e.g. 備考 was not parsed upstream)
    numeric = [m for m in cols if m["key"] not in ("group", "no", "name")]
    keep = [m for m in cols if m["key"] in ("group", "no", "name")]
    for m in numeric:
        if any(cell(i["fields"].get(m["key"])) for i in doc["items"]):
            keep.append(m)
    cols = keep
    out = DATA / "jp-food-composition-2023-8th-edition.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([m["label"] + (f'（{m["unit"]}）' if m.get("unit") else "") for m in cols])
        for item in doc["items"]:
            row = []
            for m in cols:
                k = m["key"]
                if k in ("group", "no", "name"):
                    row.append(item.get(k, ""))
                else:
                    row.append(cell(item["fields"].get(k)))
            w.writerow(row)
    return len(doc["items"]), len(cols)


def build_prefs() -> tuple[int, int]:
    doc = json.loads(STATS.read_text(encoding="utf-8"))
    cols = [
        ("code", "都道府県コード", ""),
        ("name", "都道府県", ""),
        ("population_1000", "人口", "千人"),
        ("aging_pct", "高齢化率", "%"),
        ("density", "人口密度", "人/km2"),
        ("area_km2", "面積", "km2"),
        ("population_1000", "人口（人換算）", "人"),
    ]
    out = DATA / "japan-prefectures-population-aging-density.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow([c[1] + ("" if not c[2] else f"（{c[2]}）") for c in cols] + ["基準日"])
        for p in doc["items"]:
            row = []
            for key, _label, unit in cols:
                if key == "population_1000" and unit == "人":
                    row.append("" if p.get("population_1000") is None else f'{p["population_1000"] * 1000:.0f}')
                else:
                    v = p.get(key)
                    if v is None:
                        row.append("")
                    elif isinstance(v, (int, float)):
                        txt = f"{v:.2f}".rstrip("0").rstrip(".")
                        row.append(txt)
                    else:
                        row.append(str(v))
            row.append(f'pop {doc["as_of_pop"]} / aging {doc["as_of_aging"]} / area {doc["as_of_area"]}')
            w.writerow(row)
    return len(doc["items"]), len(cols) + 1


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    rows, cols = build_foods()
    print(f"food: {rows} rows x {cols} cols")
    rows, cols = build_prefs()
    print(f"pref: {rows} rows x {cols} cols")


if __name__ == "__main__":
    main()
