import json
from pathlib import Path
from src.model import predict

def test_component_prediction_with_file(tmp_path):
    """
    Component test:
    - uses file system
    - verifies interaction between data source and model logic
    """

    # create a temporary input file
    sample_input = {"user_id": "component_user"}
    file_path = tmp_path / "input.json"
    file_path.write_text(json.dumps(sample_input))

    # read from file (simulating a data source)
    loaded_input = json.loads(file_path.read_text())

    # call serving logic
    result = predict(loaded_input)

    # assertions
    assert "prediction" in result
    assert "score" in result