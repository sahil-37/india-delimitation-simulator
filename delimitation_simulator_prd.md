# Product Requirements Document (PRD)

| | |
|---|---|
| **Product Name** | India Lok Sabha Delimitation & Seat Apportionment Simulator |
| **Version** | 1.0 |
| **Status** | Active Prototype |
| **Source dataset** | `india_lok_sabha_delimitation_source_dataset.csv` (36 rows) |

---

## 1. Problem Statement & Context

India's 543 elected Lok Sabha seats have remained frozen at the 1971 Census inter-state distribution under the 42nd and 84th Constitutional Amendments. Policy proposals, such as the Delimitation (Second) Bill, 2026, propose expanding the Lok Sabha by 50% (to 824 seats) across the board while maintaining 1971 proportional shares. This creates a core constitutional dilemma:

- **Democratic Equality ("One Person, One Vote"):** High-growth states (e.g., Bihar, Uttar Pradesh, Rajasthan) suffer severe vote dilution, with up to 1.6× more citizens per MP than southern states.
- **Federal Equity & Demographic Stabilization:** States that successfully stabilized population growth early (e.g., Tamil Nadu, Kerala) argue that pure population-based reapportionment penalizes effective governance and family planning compliance.

**Goal:** Build an interactive, transparent simulation tool that allows policy researchers, journalists, and citizens to model composite apportionment formulas across multiple Census baselines and evaluate regional trade-offs in real time.

## 2. Target Users

- **Policy Analysts & Constitutional Researchers:** Testing alternative devolution formulas (e.g., Finance Commission-style multi-criteria weights) before parliamentary debates.
- **Data Journalists & Educators:** Visualizing north-south representation shifts and exporting clean state-level datasets for reporting.
- **Civic Enthusiasts & Students:** Exploring how Census baselines (1971 vs. 2001 vs. 2011 vs. 2026 projections) impact parliamentary seat shares.

## 3. Core Functional Requirements

### 3.1 Apportionment Engine & Mathematical Model

**Composite Formula.** Calculate state/UT seat allocation $S_i$ for a user-defined house size $N \in [543, 1000]$ using the Largest Remainder (Hamilton) Method:

$$
S_i = B_i + \left(N - \sum_j B_j\right) \times \left[ w_1 \left(\frac{P_{i,\text{latest}}}{\sum_j P_{j,\text{latest}}}\right) + w_2 \left(\frac{P_{i,1971}}{\sum_j P_{j,1971}}\right) + w_3 \left(\frac{D_i}{\sum_j D_j}\right) \right]
$$

**Demographic Performance Score ($D_i$).** Computed as

$$
D_i = P_{i,1971} \times \frac{\text{TFR}_{\text{national}}}{\text{TFR}_i}
$$

rewarding states with Total Fertility Rates below the national benchmark.

**Constitutional Small-State Floor ($B_i$).** Toggleable safeguard implementing Article 81(1)(b) to guarantee minimum floor seats for states/UTs with a 2011 population under 6 million (`small_state_floor_eligible = True` in the dataset).

### 3.2 Interactive Controls & Presets

- **House Size Selector:** Continuous slider (543 to 1000) plus quick-select buttons for 543 (Current), 824 (2026 Bill), 888 (New Parliament Lok Sabha chamber capacity), and 1000.
- **Census Dataset Switcher:** Toggle target population ($P_{i,\text{latest}}$) between 2001 Census, 2011 Census, 2026/27 Projections, and 2011 adult (18+) population.
- **Fertility Benchmark Toggle:** Switch between historical 2011 SRS TFR ($\text{TFR}_{\text{nat}} = 2.40$) and NFHS-5 / Modern TFR ($\text{TFR}_{\text{nat}} = 2.00$).
- **Weight Sliders with Auto-Lock:** Independent sliders for $w_1$, $w_2$, and $w_3$ with an optional *Auto-lock 100%* mode that proportionally rebalances remaining weights when one slider moves.
- **1-Click Policy Presets:**

| Preset | $w_1$ Pop | $w_2$ 1971 | $w_3$ TFR |
|---|---:|---:|---:|
| 2026 Bill (Uniform 50%) | 0% | 100% | 0% |
| Balanced Hybrid | 50% | 35% | 15% |
| Pure Population (1P1V) | 100% | 0% | 0% |
| 15th Finance Commission Style | 45% | 15% | 40% |
| Demographic Reward Heavy | 35% | 25% | 40% |

### 3.3 Analytics, Visualization & Data Export

- **Executive KPI Strip:** Real-time metrics tracking South India (5 States) seat share, Hindi Heartland (10 States/UTs) seat share, Average Population per MP, and the Vote Disparity Index (max/min population per seat across major states).
- **Interactive Bar Chart:** Grouped comparison (Current vs. Uniform Freeze vs. Simulated Model) with view filters for Top 12 States, North vs. South Key States, and Biggest Movers.
- **36-State Sortable & Filterable Table:** Searchable by state name/code, filterable by 6 geographic regions, sortable across all 11 columns, with dynamic subtotal footers.
- **CSV Export:** One-click download of the active simulation results tagged with house size and weight parameters.

## 4. Source Data Architecture & Governance

**Granularity:** All 36 modern States and Union Territories (post-2014 Telangana split, post-2019 J&K/Ladakh reorganization, and post-2020 DNHDD merger).

**Primary Sources:**

- **Seat & Reservation Baselines:** Election Commission of India (Delimitation Order, 2008 & 2023 Assam/J&K orders) and the Delimitation (Second) Bill, 2026 schedule.
- **Historical Populations (1971, 2001, 2011):** Office of the Registrar General & Census Commissioner, India (district-reconstructed back-series for post-2000/2014/2019 state boundaries).
- **Adult (18+) population:** Census 2011 Table C-13 (single-year age returns): the India/States Appendix A file plus the Andhra Pradesh and Jammu & Kashmir district files, used for the Telangana and Ladakh splits. "Age not stated" is distributed pro rata.
- **Projections & Fertility:** National Commission on Population (2026/27 projections), Sample Registration System (2011 SRS), and NFHS-5.

**Dataset schema** (`india_lok_sabha_delimitation_source_dataset.csv`):

| Column | Type | Description |
|---|---|---|
| `state_ut` | string | State / Union Territory name |
| `entity_type` | enum | `State` or `Union Territory` |
| `region` | enum | North/Central, West, East, South, Northeast |
| `seats_current_543` | int | Current Lok Sabha seats (sums to 543) |
| `seats_gen_current` / `seats_sc_current` / `seats_st_current` | int | Current General / SC / ST split |
| `seats_bill_2026_824` | int | Delimitation (Second) Bill, 2026 allocation (sums to 824) |
| `pop_1971_separated` | int | 1971 Census, reconstructed to current boundaries |
| `pop_2001_separated` | int | 2001 Census, reconstructed to current boundaries |
| `pop_2011_census` | int | 2011 Census |
| `pop_2026_projected` | int | 2026 projected population |
| `pop_2011_adult18` | int | 2011 Census population aged 18+, from Table C-13, reconstructed to current boundaries (see `c13_adult_population.py`) |
| `tfr_2011_srs` | float | Total Fertility Rate, SRS 2011 |
| `tfr_nfhs5_latest` | float | Total Fertility Rate, NFHS-5 (2019–21) |
| `small_state_floor_eligible` | bool | Article 81(1)(b) small-state flag (2011 pop < 6M) |

## 5. Non-Functional Requirements & Future Roadmap

**Performance & Portability:** Single-file client-side architecture (< 100 ms recalculation latency, zero backend dependencies, responsive desktop/mobile layout).

**Future Enhancements (v2.0):**

- **Intra-State SC/ST Reservation Simulator:** Dynamically recalculate General, SC, and ST seat counts per state using 2011/2027 SC/ST population shares.
- **Rajya Sabha Federal Balance Module:** Pair Lok Sabha simulations with upper-house seat caps or equal-state representation models.
- **Square-Root / Degressive Proportionality Mode:** Add sub-linear population scaling ($S_i \propto P_i^\alpha$) alongside linear weighted apportionment.

---

## Appendix A: Spec & Data Review Notes (Dec 2026)

These come from running the source dataset against the spec above. Items 1–3 change what the engine computes and should be resolved before build.

1. **The "2026 Bill" preset does not reproduce the Bill.** According to [PRS](https://prsindia.org/billtrack/the-delimitation-second-bill-2026), the Bill raises every state's and UT's *current seats* by 50%, rounding odd counts up. The dataset's `seats_bill_2026_824` column matches that rule exactly ($\lceil 1.5 \times \text{seats}_{543} \rceil$, all 36 rows). Running the preset ($w_2 = 100\%$ on 1971 population, Hamilton at $N = 824$, no floor) gives a different allocation for 32 of 36 rows: Uttar Pradesh gets 126 instead of 120, Delhi 6 instead of 11, and seven small UTs get 0. Current seat shares were never exactly proportional to 1971 population. **Fix:** make the $w_2$ basis `seats_current_543` (current seat share), or have the preset load the Bill column directly.
2. **The floor is added on top of the proportional share.** As written, $S_i = B_i + \ldots$ gives floor-eligible entities $B_i$ *plus* their proportional share. Article 81(1)(b)'s proviso exempts small states from the equal-ratio rule. It does not grant bonus seats. **Recommended:** $S_i = \max(B_i, \text{proportional allocation})$, then re-apportion the remaining seats among the other entities. Also state what $B_i$ is (1? 2? current seats?). UT seats are set by Parliament by law, not by the 6M proviso.
3. **Hamilton plus a house-size slider produces the Alabama paradox.** With pure 2026 population and a 1-seat floor, increasing $N$ by one seat makes some entity *lose* a seat at 70 of the 457 sizes between 544 and 1000 (first at $N = 547$: Mizoram). On a slider, users will see this. **Recommended:** offer a house-monotone divisor method such as Huntington–Hill (used for the US House) or Webster/Sainte-Laguë, at least as the default.
4. **Bill status has moved past "proposal".** PRS lists it as introduced Nov 30, 2026, passed by the Lok Sabha Dec 1, and passed by the Rajya Sabha Dec 3. It raises the Article 81 cap from 550 to 850 (up to 815 from states, 35 from UTs). The dataset's 824 split is 792 state and 32 UT seats, inside both caps. The house-size slider's 1000 setting exceeds the new constitutional maximum and should be labelled hypothetical.
5. **Vote-disparity figure.** Among states with ≥10 seats, max/min population per current seat is **1.64×** on 2011 Census (Rajasthan/Kerala) and **1.85×** on 2026 projections. "Up to 1.6×" understates the 2026 case.
6. **The "15th Finance Commission Style" label is inaccurate.** The 15th FC's devolution criteria were income distance 45%, population (2011) 15%, area 15%, forest & ecology 10%, demographic performance 12.5%, tax effort 2.5%. It did not use 1971 population. Rename the preset (e.g., "FC-inspired") or cite the weights' actual basis.
7. **KPI groupings are undefined.** List the 5 "South" states and the 10 "Hindi Heartland" states/UTs explicitly in the spec.
8. **Source date.** The J&K Delimitation Commission's final order was 2022, not 2023. The Assam order was 2023.
9. **Data provenance gaps to close before publishing:**
   - `pop_2026_projected` values are rounded and the dataset doesn't cite them to a specific table. Cite the Technical Group on Population Projections (2020) table used. Dadra & Nagar Haveli and Daman & Diu (1.45M, vs. 0.59M in 2011) looks high and should be checked.
   - `tfr_2011_srs`: SRS 2011 publishes state TFR only for larger states. Telangana did not exist as a state in 2011, and most NE states and UTs have no SRS TFR. Either source those values or mark them as imputed.
   - The population-weighted mean of `tfr_2011_srs` is 2.47, vs. the 2.40 national benchmark used in the toggle. Decide whether $\text{TFR}_{\text{national}}$ is the published national figure or computed from the dataset.

**Verified as correct:** Gen + SC + ST = total seats for every row. Totals are 543 and 824. `small_state_floor_eligible` matches "2011 population < 6M" for every row. The 824 column matches the Bill's published rule.
