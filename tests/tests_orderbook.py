import pytest
from source.orderbook import OrderBook

@pytest.fixture
def orderbook():
    """
    Fixture that creates a new OrderBook before each test
    and clears it after the test (after-scenario cleanup).
    """
    ob = OrderBook()
    yield ob

    # After-scenario: clear all existing orders
    ob.orders.clear()

# --------------------
# TESTS
# --------------------

def test_add_order(orderbook):
    #Test adding a single order
    orderbook.add_order({'order_id' : 1, 'type' : 'ask', 'price' : 100, 'volume' : 7})
    order = orderbook.get_order(1)
    assert order == {
        "type": "ask",
        "price": 100,
        "volume": 7
    }, "Order data mismatch after adding order"

def test_add_multiple_orders(orderbook):
    #Test adding multiple orders at once
    orders = [
        {"order_id": 1, "type": "bid", "price": 1000, "volume": 5},
        {"order_id": 2, "type": "ask", "price": 900, "volume": 10},
    ]

    orderbook.add_orders(orders)

    assert orderbook.get_order(1)["price"] == 1000
    assert orderbook.get_order(2)["price"] == 900

def test_add_duplicate_order(orderbook):
    #Test adding duplicate order
    orderbook.add_order({'order_id': 1, 'type': 'bid', 'price': 50, 'volume': 10})
    with pytest.raises(ValueError,  match='already exists'):
        orderbook.add_order({'order_id': 1, 'type': 'bid', 'price': 50, 'volume': 10})

def test_remove_order(orderbook):
    #Test removing an existing order
    orderbook.add_order({'order_id': 1, 'type': 'ask', 'price': 70, 'volume': 6})
    orderbook.remove_order(1)
    with pytest.raises(KeyError):
        orderbook.get_order(1)

def test_update_price(orderbook):
    #Test updating an existing order price
    orderbook.add_order({"order_id": 1, "type": "bid", "price": 20, "volume": 30})
    orderbook.update_order(1, price=110)
    order = orderbook.get_order(1)
    assert order["price"] == 110, "Order price update failed"

def test_snapshot_grouping(orderbook):
    #Test grouping orders by price level
    orders = [
        {"order_id": 1, "type": "bid", "price": 1000, "volume": 5},
        {"order_id": 2, "type": "bid", "price": 1000, "volume": 10},
        {"order_id": 3, "type": "ask", "price": 800, "volume": 10},
        {"order_id": 4, "type": "ask", "price": 800, "volume": 20},
    ]

    orderbook.add_orders(orders)
    snapshot = orderbook.snapshot()
    assert snapshot["Bids"] == [{"price": 1000, "volume": 15}], "Bids aggregation failed"
    assert snapshot["Asks"] == [{"price": 800, "volume": 30}] , "Asks aggregation failed"

def test_snapshot_sorting(orderbook):
    #Test correct sorting of price levels in snapshot
    orders = [
        {"order_id": 1, "type": "bid", "price": 100, "volume": 10},
        {"order_id": 2, "type": "bid", "price": 110, "volume": 10},
        {"order_id": 3, "type": "ask", "price": 200, "volume": 5},
        {"order_id": 4, "type": "ask", "price": 180, "volume": 5},
        {"order_id": 5, "type": "ask", "price": 200, "volume": 10},
    ]

    orderbook.add_orders(orders)
    snapshot = orderbook.snapshot()

    assert snapshot["Bids"] == [
        {"price": 110, "volume": 10},
        {"price": 100, "volume": 10},
    ]

    assert snapshot["Asks"] == [
        {"price": 180, "volume": 5},
        {"price": 200, "volume": 15},
    ]

def test_remove_nonexistent(orderbook):
    #Test removing an order that does not exist.
    with pytest.raises(KeyError, match="not exist"):
        orderbook.remove_order(10)

def test_update_nonexistent(orderbook):
    #Test updating an order that does not exist
    with pytest.raises(KeyError):
        orderbook.update_order(10, price=100)

def test_invalid_order_type(orderbook):
    #Test adding an order with an invalid type
    with pytest.raises(ValueError, match="Order type"):
        orderbook.add_order({
            "order_id": 1,
            "type": "type",
            "price": 1000,
            "volume": 10
        })