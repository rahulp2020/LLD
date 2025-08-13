import threading
import time

from KeyValueDb.LockRetry.lockretry import LockRetry, LockException, Retry
from KeyValueDb.Model.keyvalue import Key, Value
from KeyValueDb.Threading.threadingexecutor import ThreadingExecutor
from collections import defaultdict


class KeyValue:
    def __init__(self):
        self.store = dict()
        self.lock = threading.Lock()
        self.executor = ThreadingExecutor(4)
        self.lock_retry = LockRetry(2, 1)
        self.retry = Retry(1, 1)
        self.inverted_index = defaultdict(set)

    def _update_inverted_index(self, key: Key, value: Value):
        try:
            text = None
            if isinstance(value.value, dict):
                text = " ".join(str(v) for v in value.value.values())
            else:
                text = str(value.value)
            if text:
                for word in text.split():
                    self.inverted_index[word.lower()].add(key)
        except Exception as e:
            raise f"unable to update inverted index"

    def _put(self, key: Key, value: Value) -> str:
        try:
            if self.lock.acquire():
                if self.store.get(key):
                    self.store[key] = value
                    self._update_inverted_index(key, value)
                    return f"key - {key.name} value - {value.value}"
                else:
                    self.store[key] = value
                    print(f"retunr from put")
                    self._update_inverted_index(key, value)
                    return f"key - {key.name} value - {value.value}"
        except LockException as e:
            print(f"lock error - {e}")
        finally:
            print(f"lock released")
            self.lock.release()

    def put(self, key: Key, value: Value):
        def task():
            return self.lock_retry.execute(self._put, key, value)

        result = self.executor.submit(task)
        time.sleep(0.5)
        print(f"future status -  {result.done()}")
        return result.result()

    def _get(self, key: Key):
        if self.store.get(key):
            value = self.store.get(key)
            return f"key - {key.name} value - {value.value}"
        else:
            return f"value for key {key.name} not found"

    def get(self, key: Key):
        def task():
            return self.retry.execute(self._get, key)

        result = self.executor.submit(task)
        return result.result()

    def _search(self, keyword):
        keys = self.inverted_index.get(keyword.lower(), set())
        result = []
        for k in keys:
            value = self.store.get(k)
            result.append({"key":k.name, "value": value.value})
        return result

    def search(self, keyword):
        result = self.executor.submit(self._search, keyword)
        return result.result()
