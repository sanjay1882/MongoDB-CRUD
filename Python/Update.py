from numpy.lib.function_base import place

from Python.Connect import collections

s={"Date":"2025-05-10"}
new={"$set":{"Date":"2025-09-2025"}}
collections.update_one(s,new)
print("updated")