import json

data = {"Data": [{"Name": "Kolya"}, {"Name": "Vasya"}]}

with open("data.json", "w") as f:
    f.write(json.dumps(data, indent=2))

