import time

from KeyValueDb.keyvaluedb import KeyValue
from KeyValueDb.Model.keyvalue import Key, Value


def main():
    print("running")
    redis = KeyValue()
    key = Key(1)
    value = Value({"name": "mohiuti", "age": 12})

    print(redis.put(key, value))
    time.sleep(3)
    print(redis.get(key))
    time.sleep(2)
    print(redis.search("mohiuti"))


main()
