import pandas as pd

from .place import Place
from .host import Host


class City:
    def __init__(self, size, area_rates, bid_rule='v0'):
        self.size = size
        self.area_rates = area_rates
        self.step = 0
        self.bid_rule = bid_rule  # 'v0' = original bidding rule, 'v1' = modified

    def initialize(self):
        # One place per grid cell; place i starts owned by host i
        self.places = []
        for place_id in range(self.size * self.size):
            self.places.append(Place(place_id, place_id, self))

        for place in self.places:
            place.setup()

        # One host per place, owning it
        self.hosts = []
        for place in self.places:
            self.hosts.append(Host(place.host_id, place, self))

    def approve_bids(self, bids):
        if len(bids) == 0:
            return []

        # Most competitive bids (largest spread) first
        bids_df = pd.DataFrame(bids)
        bids_df = bids_df.sort_values('spread', ascending=False, kind='stable')

        approved = []
        buyers_done = set()   # a buyer can buy at most one place per step
        places_done = set()   # a place can be sold at most once per step
        for bid in bids_df.to_dict('records'):
            buyer_id = int(bid['buyer_id'])
            place_id = int(bid['place_id'])
            if buyer_id in buyers_done or place_id in places_done:
                continue
            approved.append(bid)
            buyers_done.add(buyer_id)
            places_done.add(place_id)
        return approved

    def execute_transactions(self, transactions):
        for t in transactions:
            buyer = self.hosts[int(t['buyer_id'])]
            seller = self.hosts[int(t['seller_id'])]
            place = self.places[int(t['place_id'])]

            # Money moves from buyer to seller
            buyer.profits -= t['bid_price']
            seller.profits += t['bid_price']

            # Ownership moves from seller to buyer
            seller.assets.remove(place.place_id)
            buyer.assets.add(place.place_id)
            place.host_id = buyer.host_id

            # Record the sale price at this step
            place.price[self.step] = t['bid_price']

    def clear_market(self):
        bids = []
        for host in self.hosts:
            bids.extend(host.make_bids())

        transactions = self.approve_bids(bids)
        if transactions:
            self.execute_transactions(transactions)
        return transactions

    def iterate(self):
        self.step += 1
        for place in self.places:
            place.update_occupancy()
        for host in self.hosts:
            host.update_profits()
        return self.clear_market()