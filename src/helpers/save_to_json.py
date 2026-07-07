import json


def save_to_json(filename, data):
    filename = f"outputs/{filename}.json"
    with open(filename, "w", encoding="utf-8") as out:
        out.write(json.dumps(data, indent=2))
        print(f"output is written on {filename}")
