import pandas as pd

data = [
    ("Uttar Pradesh", "State", "North/Central", 80, 63, 17, 0, 120, 83849905, 166197921, 199812341, 241066874, 113779145, 3.3, 2.4, False),
    ("Maharashtra", "State", "West", 48, 39, 5, 4, 72, 50412235, 96878627, 112374333, 129360000, 76131386, 1.8, 1.7, False),
    ("West Bengal", "State", "East", 42, 30, 10, 2, 63, 44312011, 80176197, 91276115, 100600000, 61239708, 1.7, 1.6, False),
    ("Bihar", "State", "East", 40, 34, 6, 0, 60, 42126236, 82998509, 104099452, 132000000, 56411543, 3.6, 3.0, False),
    ("Tamil Nadu", "State", "South", 39, 32, 7, 0, 59, 41199168, 62405679, 72147030, 77500000, 51466129, 1.7, 1.8, False),
    ("Madhya Pradesh", "State", "North/Central", 29, 19, 4, 6, 44, 30016625, 60348023, 72626809, 89500000, 43834041, 3.1, 2.0, False),
    ("Karnataka", "State", "South", 28, 21, 5, 2, 42, 29299014, 52850562, 61095297, 68800000, 41732567, 1.9, 1.7, False),
    ("Gujarat", "State", "West", 26, 20, 2, 4, 39, 26697475, 50671017, 60439692, 73800000, 39440139, 2.4, 1.9, False),
    ("Andhra Pradesh", "State", "South", 25, 20, 4, 1, 38, 27684813, 45222736, 49386799, 53700000, 34190074, 1.8, 1.7, False),
    ("Rajasthan", "State", "North/Central", 25, 18, 4, 3, 38, 25765806, 56507188, 68548437, 83600000, 40300560, 3.0, 2.0, False),
    ("Odisha", "State", "East", 21, 13, 3, 5, 32, 21944615, 36804660, 41974218, 47100000, 27520075, 2.2, 1.8, False),
    ("Kerala", "State", "South", 20, 18, 2, 0, 30, 21347375, 31841374, 33406061, 36200000, 23991184, 1.8, 1.8, False),
    ("Telangana", "State", "South", 17, 12, 3, 2, 26, 15817895, 30987271, 35193978, 38600000, 23658251, 1.8, 1.8, False),
    ("Assam", "State", "Northeast", 14, 11, 1, 2, 21, 14625152, 26655528, 31205576, 36800000, 19120565, 2.4, 1.9, False),
    ("Jharkhand", "State", "East", 14, 8, 1, 5, 21, 14227133, 26945829, 32988134, 40900000, 19102838, 2.9, 2.3, False),
    ("Punjab", "State", "North/Central", 13, 9, 4, 0, 20, 13551060, 24358999, 27743338, 31300000, 18990477, 1.8, 1.6, False),
    ("Chhattisgarh", "State", "North/Central", 11, 6, 1, 4, 17, 11637494, 20833803, 25545198, 31200000, 15787932, 2.7, 1.8, False),
    ("Haryana", "State", "North/Central", 10, 8, 2, 0, 15, 10036808, 21144564, 25351462, 31300000, 16220395, 2.3, 1.9, False),
    ("Delhi (NCT)", "Union Territory", "North/Central", 7, 6, 1, 0, 11, 4065698, 13850507, 16787941, 22400000, 11245249, 1.8, 1.6, False),
    ("Jammu & Kashmir", "Union Territory", "North/Central", 5, 5, 0, 0, 8, 4511341, 9907161, 12267013, 13900000, 7349530, 1.9, 1.4, False),
    ("Uttarakhand", "State", "North/Central", 5, 4, 1, 0, 8, 4491239, 8489349, 10086292, 12000000, 6279914, 2.1, 1.9, False),
    ("Himachal Pradesh", "State", "North/Central", 4, 3, 1, 0, 6, 3460434, 6077900, 6864602, 7600000, 4707651, 1.8, 1.7, False),
    ("Tripura", "State", "Northeast", 2, 1, 0, 1, 3, 1556342, 3199203, 3673917, 4250000, 2445370, 1.7, 1.7, True),
    ("Manipur", "State", "Northeast", 2, 1, 0, 1, 3, 1072753, 2293896, 2855794, 3300000, 1819443, 2.2, 2.2, True),
    ("Meghalaya", "State", "Northeast", 2, 0, 0, 2, 3, 1011699, 2318822, 2966889, 3450000, 1584035, 2.9, 2.9, True),
    ("Goa", "State", "West", 2, 2, 0, 0, 3, 795120, 1347668, 1458545, 1600000, 1075899, 1.5, 1.3, True),
    ("Arunachal Pradesh", "State", "Northeast", 2, 2, 0, 0, 3, 467511, 1097968, 1383727, 1600000, 793527, 2.1, 1.8, True),
    ("Dadra & Nagar Haveli and Daman & Diu", "Union Territory", "West", 2, 1, 0, 1, 3, 136842, 378694, 586956, 1450000, 394587, 2.3, 1.8, True),
    ("Nagaland", "State", "Northeast", 1, 1, 0, 0, 2, 516449, 1990036, 1978502, 2300000, 1157584, 1.8, 1.7, True),
    ("Puducherry", "Union Territory", "South", 1, 1, 0, 0, 2, 471707, 974345, 1247953, 1750000, 889336, 1.6, 1.5, True),
    ("Mizoram", "State", "Northeast", 1, 0, 0, 1, 2, 332390, 888573, 1097206, 1280000, 674668, 2.0, 1.9, True),
    ("Chandigarh", "Union Territory", "North/Central", 1, 1, 0, 0, 2, 257251, 900635, 1055450, 1280000, 731224, 1.6, 1.4, True),
    ("Sikkim", "State", "Northeast", 1, 1, 0, 0, 2, 209843, 540851, 610577, 710000, 404348, 1.5, 1.1, True),
    ("Andaman & Nicobar Islands", "Union Territory", "South", 1, 1, 0, 0, 2, 115133, 356152, 380581, 410000, 268163, 1.5, 1.3, True),
    ("Ladakh", "Union Territory", "North/Central", 1, 1, 0, 0, 2, 105291, 236539, 274289, 310000, 189392, 1.6, 1.3, True),
    ("Lakshadweep", "Union Territory", "South", 1, 0, 0, 1, 2, 31810, 60650, 64473, 70000, 44536, 1.6, 1.4, True),
]

columns = [
    "state_ut", "entity_type", "region",
    "seats_current_543", "seats_gen_current", "seats_sc_current", "seats_st_current",
    "seats_bill_2026_824",
    "pop_1971_separated", "pop_2001_separated", "pop_2011_census", "pop_2026_projected",
    "pop_2011_adult18",
    "tfr_2011_srs", "tfr_nfhs5_latest", "small_state_floor_eligible",
]

df = pd.DataFrame(data, columns=columns)
df.to_csv("india_lok_sabha_delimitation_source_dataset.csv", index=False)
print("Saved CSV. Rows:", len(df), "Total 543:", df["seats_current_543"].sum(), "Total 824:", df["seats_bill_2026_824"].sum())
