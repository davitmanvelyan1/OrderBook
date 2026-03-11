# OrderBook

A simple **exchange order book** that tracks buy (bid) and sell (ask) orders.  

### Features
- Add single or multiple orders  
- Delete orders by ID  
- Get or update order details by ID  
- Snapshot of the book with aggregated volume per price  
  - Asks sorted ascending  
  - Bids sorted descending  

### Order Fields
- `id` (int) — unique order ID  
- `type` (str) — `"bid"` or `"ask"`  
- `price` (int) — price per unit  
- `volume` (int) — number of lots  

### Example Snapshot
```python
{
    'Asks': [{'price': 101, 'volume': 10}],
    'Bids': [{'price': 100, 'volume': 7}]
}