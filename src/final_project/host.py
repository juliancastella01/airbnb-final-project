class Host:
    def __init__(self, host_id, place, city, profits=0):
        self.host_id = host_id
        self.city = city
        self.profits = profits
        self.area = place.area             # area of origin = area of first place
        self.assets = {place.place_id}     # set of place_ids this host owns

    def update_profits(self):
        # Add this month's income from every place the host owns
        for place_id in self.assets:
            place = self.city.places[place_id]
            self.profits += place.rate * place.occupancy

    def make_bids(self):
        # 1. Opportunities: neighbours of any owned place that we don't own yet
        opportunities = set()
        for place_id in self.assets:
            for neighbour_id in self.city.places[place_id].neighbours:
                if neighbour_id not in self.assets:
                    opportunities.add(neighbour_id)

        # 2. Bid on every opportunity we can afford
        bids = []
        for pid in sorted(opportunities):
            place = self.city.places[pid]
            last_step = max(place.price)          # most recent sale
            ask_price = place.price[last_step]
            if self.profits >= ask_price:
                if self.city.bid_rule == 'v0':
                    # Original rule (v0): bid ALL available profits
                    bid_price = self.profits
                else:
                    # Modified rule (v1): pay the asking price + 10%, never more than we have
                    bid_price = min(self.profits, ask_price * 1.10)

                bids.append({
                    'place_id': pid,
                    'seller_id': place.host_id,
                    'buyer_id': self.host_id,
                    'spread': self.profits - ask_price,
                    'bid_price': bid_price,
                })
        return bids