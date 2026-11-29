import os
import random

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd

from final_project.city import City

# --- Settings from the brief ---
SEED = 42
SIZE = 10
STEPS = 180  # 15 years x 12 months
AREA_RATES = {0: (100, 200), 1: (50, 250), 2: (250, 350), 3: (150, 450)}
AREA_COLOURS = {0: 'tab:blue', 1: 'tab:orange', 2: 'tab:green', 3: 'tab:red'}
AREA_NAMES = {0: 'Area 0 (bottom-left)', 1: 'Area 1 (bottom-right)',
              2: 'Area 2 (top-left)', 3: 'Area 3 (top-right)'}


def millions(x, _):
    return f'{x / 1e6:.1f}M'


def latest_price(place):
    return place.price[max(place.price)]


def run_simulation():
    random.seed(SEED)  # same seed -> same results every run
    city = City(SIZE, AREA_RATES)
    city.initialize()

    # Average latest price per area, recorded every step (for graph 2)
    history = []
    for _ in range(STEPS):
        city.iterate()
        for area in range(4):
            prices = [latest_price(p) for p in city.places if p.area == area]
            history.append({'step': city.step, 'area': area,
                            'avg_price': sum(prices) / len(prices)})
    return city, pd.DataFrame(history)


def host_wealth(city):
    # Wealth = current profits + latest sale price of every place owned
    rows = []
    for host in city.hosts:
        property_value = sum(latest_price(city.places[pid]) for pid in host.assets)
        rows.append({'host_id': host.host_id, 'area': host.area,
                     'wealth': host.profits + property_value})
    return pd.DataFrame(rows).sort_values('wealth').reset_index(drop=True)


def plot_graph1(wealth, path):
    fig, ax = plt.subplots(figsize=(12, 5))
    colours = [AREA_COLOURS[a] for a in wealth['area']]
    ax.bar(range(len(wealth)), wealth['wealth'], color=colours)

    # One legend entry per area
    for area, colour in AREA_COLOURS.items():
        ax.bar(0, 0, color=colour, label=AREA_NAMES[area])
    ax.legend(title='Area of origin')

    ax.set_title(f'Host wealth after {STEPS // 12} years, sorted from smallest to largest')
    ax.set_xlabel('Hosts (sorted by wealth)')
    ax.set_ylabel('Wealth (profits + value of places owned)')
    ax.yaxis.set_major_formatter(FuncFormatter(millions))
    ax.set_xticks([])
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_graph2(history, path):
    fig, ax = plt.subplots(figsize=(10, 5))
    for area in range(4):
        data = history[history['area'] == area]
        ax.plot(data['step'] / 12, data['avg_price'],
                color=AREA_COLOURS[area], label=AREA_NAMES[area])

    ax.set_title('Average place price by area: prices keep rising while nightly rates never change')
    ax.set_xlabel('Years')
    ax.set_ylabel('Average latest sale price')
    ax.yaxis.set_major_formatter(FuncFormatter(millions))
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    os.makedirs('reports', exist_ok=True)
    city, history = run_simulation()
    wealth = host_wealth(city)

    plot_graph1(wealth, 'reports/graph1.png')
    plot_graph2(history, 'reports/graph2_v0.png')

    print(f'Simulated {city.step} steps.')
    print(f'Richest host: {int(wealth.iloc[-1]["host_id"])} '
          f'(area {int(wealth.iloc[-1]["area"])}), wealth {wealth.iloc[-1]["wealth"]:,.0f}')
    print('Saved reports/graph1.png and reports/graph2_v0.png')


if __name__ == '__main__':
    main()