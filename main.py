import os
from logger import Logger
from fix_parser import FixParser
from risk_engine import RiskEngine
from order import Order

# Ensure fresh events.json
if os.path.exists("events.json"):
    os.remove("events.json")

# Globals for integration test
log = Logger(path="events.json")
parser = FixParser()
risk = RiskEngine(logger=log)

def main():
    order = Order(symbol="AAPL", qty=10, side="BUY")
    log.log("OrderCreated", order.to_dict())
    risk.validate(order)
    log.save()

main()
