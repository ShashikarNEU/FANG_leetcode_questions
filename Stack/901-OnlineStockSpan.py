# Monotonic Stack Pattern
# But we use [price, stock] here in O(1) operation. we track the consective property in stock variable. if price >= stack[-1][0], pop it and add it to stock.
# Dry run :- [100, 80, 60, 70, 60, 75, 86]. Do a dry run on and figure it out!

class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        price_span = 1
        while self.stack and self.stack[-1][0] <= price:
            stack_price, stack_span = self.stack.pop()
            price_span += stack_span

        self.stack.append([price, price_span])
        return price_span
        
# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)