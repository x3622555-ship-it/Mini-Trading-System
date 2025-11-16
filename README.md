# Mini Trading System

This is a mini trading system implemented in Python with the following features:

- **Order management:** Create and track orders (`Order` class).
- **Risk management:** Validate order size and position limits (`RiskEngine`).
- **Event logging:** Logs all events to `events.json` (`Logger`).
- **FIX message parsing:** Simple parser for FIX messages (`FixParser`).
- **Integration test:** Confirms events are properly created and logged.

---

## Project Structure

mini_trading_system/
│
├─ main.py
├─ logger.py
├─ order.py
├─ risk_engine.py
├─ fix_parser.py
├─ tests/
│ ├─ test_logger.py
│ ├─ test_order.py
│ ├─ test_risk_engine.py
│ ├─ test_fix_parser.py
│ └─ test_integration.py


---

## Setup

1. Create a Python virtual environment:

```bash
python -m venv .venv

- Activate the virtual environment
- Install dependencies
- Run the System
- Run Unit Tests