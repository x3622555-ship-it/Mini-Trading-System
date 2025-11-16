import os
import json
from logger import Logger

def test_logger_saves_events(tmp_path):
    test_file = tmp_path / "events.json"
    log = Logger(path=str(test_file))
    log.log("TestEvent", {"value": 123})
    log.save()

    assert os.path.exists(test_file)

    with open(test_file) as f:
        data = json.load(f)

    assert len(data) == 1
    assert data[0]["type"] == "TestEvent"
