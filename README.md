# Airbnb Final Project – Programming I (UPF)

## Group members

| Full name | GitHub username |
| --- | --- |
| Julian Castella | [juliancastella01](https://github.com/juliancastella01) |
| Pol Garcia Baró | [polgarcia09](https://github.com/polgarcia09) |

## Datasets

Both files come from [Inside Airbnb](https://insideairbnb.com/get-the-data/), release of 17 September 2026 (licence CC BY 4.0). Download them and save them in the `data/` folder with exactly these names:

| City | Download link | Save as |
| --- | --- | --- |
| Barcelona | https://data.insideairbnb.com/spain/catalonia/barcelona/2026-09-17/visualisations/listings.csv | `data/barcelona_listings.csv` |
| Madrid | https://data.insideairbnb.com/spain/comunidad-de-madrid/madrid/2026-09-17/visualisations/listings.csv | `data/madrid_listings.csv` |

These are the summary listings files (`visualisations/listings.csv`), not the detailed `listings.csv.gz`.

## How to run

Part 1 (simulation), from the project folder:

```bash
conda env create -f environment.yml
conda activate airbnb-project
pip install -e .
python main.py
```

`main.py` runs the 180-step simulation with seed 42 and saves `reports/graph1.png`, `reports/graph2_v0.png` (original bidding rule) and `reports/graph2_v1.png` (modified rule).

Part 2 (data analysis): open `notebooks/part2.ipynb`, select the `airbnb-project` kernel and run all cells. It reads both CSV files from `data/` and saves `reports/graph3.png`.

## Rule change (Part 1)

- **Original rule (v0):** a buyer bids all of their available profits.
- **Modified rule (v1):** a buyer bids the asking price plus 10%, never more than their profits.

Both versions live in `Host.make_bids` and are selected with `City(size, area_rates, bid_rule='v0')` or `bid_rule='v1'`.

## Part 2 question

Are Airbnb listings controlled by few hosts? We compare host concentration among active listings (at least one review in the last 12 months) in Barcelona and Madrid, separately for entire homes and private rooms.

## Presentation

The three slides are in `reports/presentation.pdf`.
