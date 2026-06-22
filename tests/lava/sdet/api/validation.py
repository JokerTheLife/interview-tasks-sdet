import json
import os
from pathlib import Path

import jsonschema


def root_path() -> Path:
    """Returns project root folder."""
    return Path(__file__).parent.parent


def get_json_schema(json_path):
    return json.loads(open(os.path.join(root_path(), f"api/schemas/{json_path}")).read())


def validate_schema(data, error=None, json_path=None):
    json_schema = get_json_schema(json_path) if not error else error
    try:
        jsonschema.validate(data, json_schema)
    except jsonschema.exceptions.ValidationError as e:
        raise AssertionError("ValidationError:", e)
    except json.decoder.JSONDecodeError as e:
        raise AssertionError("JSONDecodeError:", e)
