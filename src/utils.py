import json


def parse_json_string(text_json: str) -> dict | None:
    len_string = len(text_json)
    first_index = text_json.find("{")
    last_index = len_string - text_json[::-1].find("}")
    try:
        data = json.loads(text_json[first_index:last_index])
        return data
    except json.JSONDecodeError as e:
        raise Exception(e)
