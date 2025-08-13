import threading
import time

from Cache.strategies.evictionstrategy import LRUCache
from Cache.model.data import Key, Value
from Cache.model.node import Node
from Cache.threadpool.threads import ThreadPool
from Cache.utils.Exception import LockNotAcquire
from Cache.utils.retry import Retry, LockRetry


class Cache:
    def __init__(self):
        self.strategy = LRUCache(3)
        self.executor = ThreadPool(3)
        self.lock = threading.Lock()
        self.lock_retry = LockRetry(2, 2)
        self.retry = Retry(2, 1)

    def _put(self, node: Node):
        try:
            if self.lock.acquire(timeout=2):
                print(f"lock acquired")
                return self.strategy.put(node)
            else:
                pass
        except LockNotAcquire as e:
            raise LockNotAcquire(f"lock cant be aquire")
        except Exception as e:
            raise f"cannot acquire lock"
        finally:
            if self.lock.locked():
                self.lock.release()

    def put(self, key: Key, value: Value):
        node = Node(key, value)

        def task():
            print("running task")
            return self.lock_retry.execute(self._put, node)

        result = self.executor.submit(task)
        time.sleep(2)
        return result.result()

    def _get(self, key):
        try:
            return self.strategy.get(key)
        except Exception as e:
            raise Exception(f"error while fetching")

    def get(self, key: Key):
        def task():
            return self.retry.execute(self._get, key)

        result = self.executor.submit(task, key)
        return result.result()
