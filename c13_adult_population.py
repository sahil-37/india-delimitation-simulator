"""Derive 2011 adult (18+) population for the 36 current states/UTs from Census 2011 C-13.

Source files (Office of the Registrar General & Census Commissioner, India):
  DDW-0000C-13A.xlsx  C-13 Appendix A, India & States/UTs
                      https://censusindia.gov.in/nada/index.php/catalog/1535
  DDW-2800C-13.xls    C-13, Andhra Pradesh (with districts)
                      https://censusindia.gov.in/nada/index.php/catalog/1438
  DDW-0100C-13.xls    C-13, Jammu & Kashmir (with districts)
                      https://censusindia.gov.in/nada/index.php/catalog/1451

Boundary reconstruction:
  Telangana          = undivided Andhra Pradesh districts 01-10 (Adilabad ... Khammam)
  Andhra Pradesh     = undivided Andhra Pradesh minus those districts
  Ladakh             = Leh (03) + Kargil (04);  Jammu & Kashmir = state minus Ladakh
  DNH and Daman & Diu = Dadra & Nagar Haveli (26) + Daman & Diu (25)

"Age not stated" persons are distributed pro rata to each area's stated ages:
  adults = stated_18plus + not_stated * stated_18plus / (stated_18plus + stated_under18)

Usage:  python c13_adult_population.py DDW-0000C-13A.xlsx DDW-2800C-13.xls DDW-0100C-13.xls
Needs:  openpyxl, xlrd
"""
import sys
from collections import Counter, defaultdict

import openpyxl
import xlrd


def bucket(age):
    if age == "All ages":
        return "all"
    if age == "Age not stated":
        return "ns"
    if age == "100+" or (isinstance(age, (int, float)) and age >= 18):
        return "a18"
    return "u18"


def tally(rows, area_col, age_col, pop_col):
    out = defaultdict(Counter)
    for r in rows:
        if len(r) <= pop_col or not r[area_col]:
            continue
        out[str(r[area_col]).strip()][bucket(r[age_col])] += int(r[pop_col] or 0)
    for area, c in out.items():
        assert c["a18"] + c["u18"] + c["ns"] == c["all"], area
    return out


def states_from_c13a(path):
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True).active
    # Literate and Illiterate rows are summed into one tally per area.
    return tally(ws.iter_rows(min_row=8, values_only=True), 3, 5, 6)


def districts_from_c13(path):
    ws = xlrd.open_workbook(path).sheet_by_index(0)
    return tally((ws.row_values(i) for i in range(7, ws.nrows)), 3, 4, 5)


def adults(c):
    stated = c["a18"] + c["u18"]
    return c["a18"] + c["ns"] * c["a18"] / stated


def main(c13a, ap, jk):
    st = {k.split("(")[-1].rstrip(")"): v for k, v in states_from_c13a(c13a).items() if k.startswith("State")}
    apd, jkd = districts_from_c13(ap), districts_from_c13(jk)

    def sum_areas(src, names):
        c = Counter()
        for n in names:
            c.update(src[n])
        return c

    tg = sum_areas(apd, [k for k in apd if k.startswith("District") and int(k.split("(")[-1][:-1]) <= 10])
    la = sum_areas(jkd, ["District - Leh(Ladakh) (03)", "District - Kargil (04)"])
    units = {
        "Uttar Pradesh": st["09"], "Maharashtra": st["27"], "West Bengal": st["19"], "Bihar": st["10"],
        "Tamil Nadu": st["33"], "Madhya Pradesh": st["23"], "Karnataka": st["29"], "Gujarat": st["24"],
        "Andhra Pradesh": st["28"] - tg, "Rajasthan": st["08"], "Odisha": st["21"], "Kerala": st["32"],
        "Telangana": tg, "Assam": st["18"], "Jharkhand": st["20"], "Punjab": st["03"],
        "Chhattisgarh": st["22"], "Haryana": st["06"], "Delhi (NCT)": st["07"], "Jammu & Kashmir": st["01"] - la,
        "Uttarakhand": st["05"], "Himachal Pradesh": st["02"], "Tripura": st["16"], "Manipur": st["14"],
        "Meghalaya": st["17"], "Goa": st["30"], "Arunachal Pradesh": st["12"],
        "Dadra & Nagar Haveli and Daman & Diu": st["25"] + st["26"], "Nagaland": st["13"], "Puducherry": st["34"],
        "Mizoram": st["15"], "Chandigarh": st["04"], "Sikkim": st["11"], "Andaman & Nicobar Islands": st["35"],
        "Ladakh": la, "Lakshadweep": st["31"],
    }
    print("state_ut,pop_2011_census_check,pop_2011_adult18")
    for name, c in units.items():
        print(f"{name},{c['all']},{round(adults(c))}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
