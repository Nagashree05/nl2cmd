import json

with open("data/commands.json", "r") as f:
    data = json.load(f)

print("Total samples:", len(data))
print("First 3 samples:")
for item in data[:3]:
    print(item)
