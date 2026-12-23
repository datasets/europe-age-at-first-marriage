"""Build average age at first marriage (women, men) and at first birth by European country and year from Eurostat.

Sources: Eurostat tables demo_nind (mean age at first marriage) and demo_find (mean age of women at birth of first child).
Writes data/age-at-first-marriage.csv (countries) and data/metropolitan-france.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data"
TABLES = {"demo_nind": {"FAGEMAR1": "women", "MAGEMAR1": "men"}, "demo_find": {"AGEMOTH1": "birth"}}
HEADER = ["DATAFLOW", "LAST UPDATE", "freq", "indic_de", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]
FLAGS = {"b": "break in series", "e": "estimated", "p": "provisional"}

# Eurostat's copyright notice does not allow commercial reuse of data for countries outside the EU, EFTA and the
# official candidates, so only those three groups are kept. Status checked 23 December 2026. Add a country here when
# it becomes a candidate; take one out if it loses that status. Groups such as the EU and euro area are left out too.
EU = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czechia",
      "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE_TOT": "Germany", "EL": "Greece",
      "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg",
      "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia",
      "SI": "Slovenia", "ES": "Spain", "SE": "Sweden"}
EFTA = {"IS": "Iceland", "LI": "Liechtenstein", "NO": "Norway", "CH": "Switzerland"}
CANDIDATES = {"AL": "Albania", "BA": "Bosnia and Herzegovina", "GE": "Georgia", "MD": "Moldova", "ME": "Montenegro",
              "MK": "North Macedonia", "RS": "Serbia", "TR": "Türkiye", "UA": "Ukraine"}
COUNTRIES = {**EU, **EFTA, **CANDIDATES}
METRO = {"FX": "Metropolitan France"}  # France without its overseas departments
COLS = ["country_code", "country", "year", "women_age_first_marriage", "men_age_first_marriage",
        "women_age_first_birth", "marriage_minus_birth", "marriage_note", "birth_note"]


def fetch(table, indicators):
    url = f"{API}/{table}/A.{'+'.join(indicators)}.?format=SDMX-CSV"
    req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
    with urllib.request.urlopen(req, timeout=180) as r:
        text = r.read().decode("utf-8")
    reader = csv.DictReader(io.StringIO(text))
    assert reader.fieldnames == HEADER, (table, reader.fieldnames)
    return list(reader)


def load():
    """{(geo, year): {"women": value, ...}} and the same shape for flags."""
    values, flags = {}, {}
    for table, indicators in TABLES.items():
        rows = fetch(table, indicators)
        assert {r["indic_de"] for r in rows} == set(indicators), table
        for r in rows:
            if r["geo"] not in COUNTRIES and r["geo"] not in METRO:
                continue
            assert r["freq"] == "A" and not set(r["OBS_FLAG"]) - set(FLAGS), r
            key, series = (r["geo"], int(r["TIME_PERIOD"])), indicators[r["indic_de"]]
            assert series not in values.get(key, {}), ("duplicate", r)
            if r["OBS_VALUE"]:
                v = float(r["OBS_VALUE"])
                assert 18 <= v <= 45, r
                values.setdefault(key, {})[series] = v
            flags.setdefault(key, {})[series] = set(r["OBS_FLAG"])
    return values, flags


def table(names, values, flags):
    out = []
    for geo, name in sorted(names.items(), key=lambda kv: kv[1]):
        years = sorted(y for g, y in values if g == geo and values[g, y].keys() & {"women", "men"})
        started, previous = set(), None
        for y in years:
            v = values[geo, y]
            row = {"country_code": "DE" if geo == "DE_TOT" else geo, "country": name, "year": y,
                   "women_age_first_marriage": v.get("women", ""), "men_age_first_marriage": v.get("men", ""),
                   "women_age_first_birth": v.get("birth", ""),
                   "marriage_minus_birth": round(v["women"] - v["birth"], 1) if {"women", "birth"} <= v.keys() else ""}
            for col, group in [("marriage_note", ["women", "men"]), ("birth_note", ["birth"])]:
                marks = set()
                for s in group:
                    if s in v:
                        marks |= flags[geo, y].get(s, set())
                        # A break marked in a year that has no row here is noted on the next year that does
                        if s in started and any("b" in flags.get((geo, z), {}).get(s, ()) for z in range(previous + 1, y)):
                            marks.add("b")
                row[col] = "; ".join(FLAGS[f] for f in sorted(marks))
            started |= v.keys()
            previous = y
            out.append(row)
    keys = [(r["country"], r["year"]) for r in out]
    assert len(keys) == len(set(keys))
    return out


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {len({r['country'] for r in rows})} countries, "
          f"{min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")


def main():
    values, flags = load()
    countries, metro = table(COUNTRIES, values, flags), table(METRO, values, flags)
    assert min(r["year"] for r in countries) == 1990
    assert len(countries) >= 930 and len({r["country"] for r in countries}) >= 34, len(countries)
    assert max(r["year"] for r in countries) >= 2024 and len(metro) >= 22
    write("age-at-first-marriage.csv", countries)
    write("metropolitan-france.csv", metro)


if __name__ == "__main__":
    main()
