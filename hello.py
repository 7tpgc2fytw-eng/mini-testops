## Day 1：Read config and print device info
import json

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

print(f"device={config['device']} version={config['version']}")