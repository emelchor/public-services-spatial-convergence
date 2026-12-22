"""Join researcher-supplied source extracts locally. Requires Python 3.9+."""
import csv
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
YEARS = (2010, 2013, 2017, 2021)
INTERPOLATE = set("ITG2 ITI1 ITI2 ITI3 ITH1 ITH2 ITH3 ITH4 ITH5".split())


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def index(path, code, field, wanted):
    values = {}
    for row in rows(path):
        region = row[code].strip()
        if region not in wanted or not row["year"].strip():
            continue
        key = region, int(row["year"])
        if key[1] not in YEARS or row[field].strip() in {"", ":", "NA"}:
            continue
        if key in values:
            raise ValueError(f"Duplicate observation {key}")
        value = float(row[field])
        if not math.isfinite(value):
            raise ValueError(f"Invalid observation {key}")
        values[key] = value
    return values


def main(eqi_file, gdp_file, output):
    regions = rows(ROOT / "regions.csv")
    q = index(eqi_file, "region_code", "qualityp", {r["region_code"] for r in regions})
    g = index(gdp_file, "geo", "eur_hab", {r["geo"] for r in regions} | {"EU27_2020"})
    panel = []
    for year in YEARS:
        for row in regions:
            code = row["region_code"]
            if year == 2013 and code in INTERPOLATE:
                quality = (q[code, 2010] + q[code, 2017]) / 2
            else:
                quality = q[code, year]
            relative = 100 * g[row["geo"], year] / g["EU27_2020", year] if year != 2021 else ""
            panel.append((row["id"], year, quality, relative))
    with open(output, "x", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "year", "quality", "gdp_relative"])
        writer.writerows(panel)
    print(f"Prepared {len(panel)} local observations. Keep the output private.")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Usage: python prepare.py eqi.csv gdp.csv panel.csv")
    main(*sys.argv[1:])
