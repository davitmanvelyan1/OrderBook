from collections import defaultdict

class OrderBook:
    """
        A simple OrderBook for bids and asks orders.
        Each order contains:
            - order_id: unique number
            - type: 'bid' or 'ask'
            - price: number
            - volume: number
    """
    def __init__(self):
        # Orders dictionary-> Order ID : Order Details
        self.orders = {}

    def add_order(self, order):
        #Add a single order
        order_id = order['order_id']
        if order_id in self.orders:
            raise ValueError(f'Order with {order_id} already exists')
        if order['type'] not in ('bid', 'ask'):
            raise ValueError("Order type must be 'bid' or 'ask'")
        if order['price'] <= 0:
            raise ValueError("Order price should not be less than 0")
        if order['volume'] <= 0:
            raise ValueError("Order volume should not be less than 0")

        self.orders[order_id] = {'type': order['type'], 'price': order['price'], 'volume': order['volume']}

    def add_orders(self, orders):
        #Add multiple orders at once
        for order in orders:
            self.add_order(order)

    def remove_order(self, order_id):
        #Remove an order
        if order_id not in self.orders:
            raise KeyError(f'Order with id {order_id} does not exist')
        del self.orders[order_id]

    def get_order(self, order_id):
        #Get an existing order details
        if order_id not in self.orders:
            raise KeyError(f'Order with id {order_id} does not exist')
        return self.orders[order_id]

    def update_order(self, order_id, volume=None, price=None):
        #Update price and/or volume for an existing order
        if order_id not in self.orders:
            raise KeyError(f'Order with id {order_id} does not exist')
        if price is None and volume is None:
            raise ValueError("Either price or volume must be provided")
        if price is not None:
            if price <= 0:
                raise ValueError("Order price should not be less than 0")
            self.orders[order_id]["price"] = price
        if volume is not None:
            if volume <= 0:
                raise ValueError("Order volume should not be less than 0")
            self.orders[order_id]["volume"] = volume

    def snapshot(self):
        """ Return the current state of the order book as a dictionary:
                {
                    "Asks": [{"price": price, "volume": total_volume}, ...],
                    "Bids": [{"price": price, "volume": total_volume}, ...]
                }
            - Orders aggregated by price
            - Asks sorted ascending (lowest sell first)
            - Bids sorted descending (highest buy first)
        """
        asks = defaultdict(int)
        bids = defaultdict(int)

        for order in self.orders.values():
            if order['type'] == 'ask':
                asks[order['price']] += order["volume"]
            else:
                bids[order['price']] += order["volume"]

        asks_list = [{"price" : price, "volume" : volume} for price, volume in sorted(asks.items())]
        bids_list = [{"price" : price, "volume" : volume} for price, volume in sorted(bids.items(), reverse=True)]
        return {"Asks": asks_list, "Bids": bids_list}