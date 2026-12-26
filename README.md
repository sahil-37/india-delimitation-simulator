# Lok Sabha Seat Simulator

An interactive tool for exploring how India's parliamentary seats could be shared among its 36 states and union territories.

**[Open the simulator](https://sahil-37.github.io/india-delimitation-simulator/)**

![The simulator at 824 seats, showing seat shares, controls and the chamber](docs/screenshot.png)

## The idea

Choose how many MPs the Lok Sabha should have and what should decide each state's share: population today, the existing balance between states, or a reward for lower birth rates. The chamber, charts and state table update immediately, so you can see who gains, who loses and how equal each vote is.

## Why it matters

The split of Lok Sabha seats between states has been frozen on the 1971 Census. Populations have since grown at very different rates, and two fair principles now conflict:

- **Equal votes.** On 2011 Census figures, an MP in Rajasthan represents 1.64 times as many people as an MP in Kerala.
- **Fairness between states.** Southern states such as Kerala and Tamil Nadu slowed their population growth early. Sharing seats by population alone would shrink their voice in Parliament.

The [Delimitation (Second) Bill, 2026](https://prsindia.org/billtrack/the-delimitation-second-bill-2026) grows every state's seats by 50%, to 824 in total, which keeps today's balance. This project makes the alternatives, and their costs, easy to compare.

## What it shows

Results at 824 seats, using the built-in presets and the 2011 Census:

| Preset | Uttar Pradesh | Bihar | Tamil Nadu | Kerala | Five southern states | Vote inequality* |
|---|---:|---:|---:|---:|---:|---:|
| 2026 Bill | 120 | 60 | 59 | 30 | 195 (23.7%) | 1.62× |
| Balanced hybrid | 125 | 63 | 55 | 27 | 187 (22.7%) | 1.34× |
| Pure population | 135 | 70 | 49 | 23 | 170 (20.6%) | 1.03× |
| Adult (18+) population | 122 | 60 | 55 | 26 | 188 (22.8%) | 1.04×† |

\* Highest ÷ lowest population per MP among states with 10 or more seats today. 1.00× would be perfectly equal.<br>
† Measured in adults per MP, so not directly comparable with the other rows.

Counting adults instead of all residents gives the southern states 18 more seats than pure population, because their populations are older.

## How it works

- **Formula:** a weighted mix of population, current seat share (or 1971 population) and a fertility-based score.
- **Rounding:** Webster (default), Huntington–Hill or Hamilton. The page flags the Alabama paradox, where adding a seat to the house costs a state one.
- **Options:** small-state protection, a no-loss mode, and a dampener for the largest states.
- **Check:** the 2026 Bill preset matches the Bill's allocation in the dataset for all 36 states and union territories.
- **Build:** one HTML file in plain JavaScript, with no backend. Results export to CSV.

## Files

| File | Purpose |
|---|---|
| `index.html` | The simulator |
| `india_lok_sabha_delimitation_source_dataset.csv` | Seats, population and fertility data |
| `build_dataset.py` | Writes the CSV (needs `pandas`) |
| `c13_adult_population.py` | Derives adult population from Census 2011 Table C-13 (needs `openpyxl`, `xlrd`) |
| `delimitation_simulator_prd.md` | Product spec and data review notes |

To run it locally, open `index.html` in a browser.

## Data limits

- The 2026 populations are rounded projections and are not yet traced to a specific published table.
- Some 2011 fertility rates are imputed, including those for Telangana, most northeastern states and the union territories.
- This is an exploratory tool, not an official projection or a recommendation.

The simulator's notes section lists sources and further caveats.
