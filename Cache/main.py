from Cache.cache import Cache
from Cache.model.data import Key, Value


def main():
    lru = Cache()

    key1 = Key(1)
    v1 = Value({
        "name": "rahul",
        "age": 12
    })

    key2 = Key(2)
    v2 = Value({
        "name": "ra",
        "age": 11
    })

    key3 = Key(3)
    v3 = Value({
        "name": "rl",
        "age": 10
    })

    # result = lru.put(key1, v1)
    result = lru.put(key2, v2)
    result = lru.put(key3, v3)
    for key,value in dic.items():
        f{f"key - "}
    print(result)

main()
