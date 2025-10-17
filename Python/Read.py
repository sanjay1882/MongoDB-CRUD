import Connect
from Python.Connect import collections

event=collections.find({"date":"2025-05-10"})

for event in event:
    print(event)