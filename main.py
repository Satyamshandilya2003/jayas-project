import json
import unittest
from datetime import datetime, timezone


# ================== CONVERSION FUNCTIONS ==================

def convertFromFormat1(jsonObject):
    """
    Format 1 structure:
    - deviceID, deviceType (flat fields)
    - timestamp: already in milliseconds since epoch (int)
    - location: single string "country/city/area/factory/section"
    - operationStatus: status field
    - temp: temperature field
    """

    # Split the location string into parts
    locationParts = jsonObject["location"].split("/")

    converted = {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],  # Already in ms epoch
        "location": {
            "country":  locationParts[0],
            "city":     locationParts[1],
            "area":     locationParts[2],
            "factory":  locationParts[3],
            "section":  locationParts[4]
        },
        "data": {
            "status":      jsonObject["operationStatus"],
            "temperature": jsonObject["temp"]
        }
    }

    return converted


def convertFromFormat2(jsonObject):
    """
    Format 2 structure:
    - device.id, device.type (nested)
    - timestamp: ISO 8601 string e.g. "2021-06-23T10:57:17.783Z"
    - country, city, area, factory, section (separate flat fields)
    - data.status, data.temperature (nested)
    """

    # Convert ISO timestamp string → milliseconds since epoch
    isoTimestamp = jsonObject["timestamp"]
    dt = datetime.fromisoformat(isoTimestamp.replace("Z", "+00:00"))
    timestampMs = int(dt.timestamp() * 1000)

    converted = {
        "deviceID":   jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp":  timestampMs,
        "location": {
            "country": jsonObject["country"],
            "city":    jsonObject["city"],
            "area":    jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"]
        },
        "data": {
            "status":      jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"]
        }
    }

    return converted


# ================== DO NOT EDIT BELOW THIS LINE ==================

class TestConverters(unittest.TestCase):

    # Expected unified result
    EXPECTED = {
        "deviceID": "dh28dslkja",
        "deviceType": "LaserCutter",
        "timestamp": 1624445837783,
        "location": {
            "country": "japan",
            "city": "tokyo",
            "area": "keiyō-industrial-zone",
            "factory": "daikibo-factory-meiyo",
            "section": "section-1"
        },
        "data": {
            "status": "healthy",
            "temperature": 22
        }
    }

    # Format 1 input
    FORMAT1 = {
        "deviceID": "dh28dslkja",
        "deviceType": "LaserCutter",
        "timestamp": 1624445837783,
        "location": "japan/tokyo/keiyō-industrial-zone/daikibo-factory-meiyo/section-1",
        "operationStatus": "healthy",
        "temp": 22
    }

    # Format 2 input
    FORMAT2 = {
        "device": {
            "id": "dh28dslkja",
            "type": "LaserCutter"
        },
        "timestamp": "2021-06-23T10:57:17.783Z",
        "country": "japan",
        "city": "tokyo",
        "area": "keiyō-industrial-zone",
        "factory": "daikibo-factory-meiyo",
        "section": "section-1",
        "data": {
            "status": "healthy",
            "temperature": 22
        }
    }

    def test_format1_conversion(self):
        result = convertFromFormat1(self.FORMAT1)
        self.assertEqual(result, self.EXPECTED)
        print("✅ Format 1 conversion: PASSED")

    def test_format2_conversion(self):
        result = convertFromFormat2(self.FORMAT2)
        self.assertEqual(result, self.EXPECTED)
        print("✅ Format 2 conversion: PASSED")


if __name__ == "__main__":
    unittest.main(verbosity=2)