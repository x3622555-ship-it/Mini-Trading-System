class RiskEngine:
    def __init__(self, logger=None, max_order_size=None, max_position=None):
        self.logger = logger
        self.max_order_size = max_order_size
        self.max_position = max_position
        self.positions = {}  # current positions per symbol

    def validate(self, order):
        if self.logger:
            self.logger.log("OrderValidated", order.to_dict())

    def check(self, order):
        # Check order size
        if self.max_order_size is not None and order.qty > self.max_order_size:
            raise ValueError("Order size exceeds max_order_size")

        # Check position limit
        pos = self.positions.get(order.symbol, 0)
        if self.max_position is not None and pos + order.qty > self.max_position:
            raise ValueError("Position limit exceeded")

        # Update position
        self.positions[order.symbol] = pos + order.qty
