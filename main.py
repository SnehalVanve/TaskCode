import json
import os
from datetime import datetime

# Get the directory where main.py is located
base_dir = os.path.dirname(os.path.abspath(__file__))

# Convert timestamp (ms → ISO format)
def convert_timestamp(ms):
    return datetime.utcfromtimestamp(ms / 1000).isoformat() + "Z"


# Convert Data 1 → Unified Format
def convertFromFormat1(data):
    location_parts = data["location"].split("/")

    return {
        "device": {
            "id": data["deviceID"],
            "type": data["deviceType"]
        },
        "timestamp": convert_timestamp(data["timestamp"]),
        "country": location_parts[0],
        "city": location_parts[1],
        "area": location_parts[2],
        "factory": location_parts[3],
        "section": location_parts[4],
        "data": {
            "status": data["operationStatus"],
            "temperature": data["temp"]
        }
    }


# Convert Data 2 → Unified Format (basically normalize)
def convertFromFormat2(data):
    return {
        "device": {
            "id": data["device"]["id"],
            "type": data["device"]["type"]
        },
        "timestamp": data["timestamp"],
        "country": data["country"],
        "city": data["city"],
        "area": data["area"],
        "factory": data["factory"],
        "section": data["section"],
        "data": {
            "status": data["data"]["status"],
            "temperature": data["data"]["temperature"]
        }
    }


# MAIN EXECUTION
if __name__ == "__main__":
    with open(os.path.join(base_dir, "data-1.json"), encoding="utf-8") as f1:
        data1 = json.load(f1)

    with open(os.path.join(base_dir, "data-2.json"), encoding="utf-8") as f2:
        data2 = json.load(f2)

    result1 = convertFromFormat1(data1)
    result2 = convertFromFormat2(data2)

    # Save output
    with open(os.path.join(base_dir, "data-result.json"), "w", encoding="utf-8") as out:
        json.dump([result1, result2], out, indent=4)

    print("Conversion completed. Check data-result.json")