
import Connect
from Python.Connect import collections

event=[
    {"name": "Art Exhibition", "date": "2025-05-10", "location": "Paris", "price": 30},
    {"name": "Food Festival", "date": "2025-06-05", "location": "Tokyo", "price": 20},
]
result=collections.insert_many(event)

print("Saved")