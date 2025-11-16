from enum import Enum, auto

class OrderState(Enum):
    NEW = auto()
    ACKED = auto()
    FILLED = auto()
    CANCELED = auto()
    REJECTED = auto()

class Order:
    def __init__(self, symbol: str, qty: int, side: str):
        self.symbol = symbol
        self.qty = qty
        self.side = side
        self.state = OrderState.NEW

    def to_dict(self):
        return {
            "symbol": self.symbol,
            "qty": self.qty,
            "side": self.side,
            "state": self.state.name
        }

    def transition(self, new_state):
        allowed_transitions = {
            OrderState.NEW: {OrderState.ACKED, OrderState.REJECTED},
            OrderState.ACKED: {OrderState.FILLED, OrderState.CANCELED},
        }
        if new_state in allowed_transitions.get(self.state, set()):
            self.state = new_state
