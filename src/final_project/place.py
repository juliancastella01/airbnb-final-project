import random


class Place:
    def __init__(self, place_id, host_id, city):
        self.place_id = place_id
        self.host_id = host_id
        self.city = city

    def setup(self):
        size = self.city.size
        half = size // 2

        # Position on the grid (row 0 = bottom of the city)
        row = self.place_id // size
        col = self.place_id % size

        # Neighbours: the surrounding cells that exist on the grid
        self.neighbours = []
        for d_row in (-1, 0, 1):
            for d_col in (-1, 0, 1):
                if d_row == 0 and d_col == 0:
                    continue  # skip the place itself
                r = row + d_row
                c = col + d_col
                if 0 <= r < size and 0 <= c < size:
                    self.neighbours.append(r * size + c)

        # Area: 0 bottom-left, 1 bottom-right, 2 top-left, 3 top-right
        if row < half and col < half:
            self.area = 0
        elif row < half and col >= half:
            self.area = 1
        elif row >= half and col < half:
            self.area = 2
        else:
            self.area = 3

        # Nightly rate drawn from the area's range
        low, high = self.city.area_rates[self.area]
        self.rate = random.uniform(low, high)

        # Price history: {step: sale price}
        self.price = {0: 900 * self.rate}

    def update_occupancy(self):
        # Mean nightly rate of all places in the same area
        area_rates = [p.rate for p in self.city.places if p.area == self.area]
        area_mean = sum(area_rates) / len(area_rates)

        # Pricier than the area average -> fewer nights booked
        if self.rate > area_mean:
            self.occupancy = random.randint(5, 15)
        else:
            self.occupancy = random.randint(10, 20)