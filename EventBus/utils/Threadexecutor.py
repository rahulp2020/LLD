import threading
from EventBus.utils.config import GeneralConfig
import queue
from EventBus.utils.Task import Task


class ThreadExecutor:
    def __init__(self):
        self.GeneralConfig = GeneralConfig()
        self.num_thread = self.GeneralConfig.num_thread
        self.thread = []
        self.queues = [queue.Queue() for _ in range(self.num_thread)]

        for i in range(self.num_thread):
            thread = threading.Thread(target=self._worker, args=(i,))
            thread.daemon = True
            thread.start()
            self.thread.append(thread)

    def _worker(self, thread_id):
        q = self.queues[thread_id]
        while True:
            task = q.get()
            if task is None:
                break
            try:
                task.run()
            except Exception as e:
                print(F"Thread {thread_id} throws error - {e}")
            q.task_done()

    def _get_hash_key(self, key):
        return hash(key) % self.num_thread

    def submit(self, func, key, *args, return_result=False):
        task = Task(func, result_needed=return_result)
        index = self._get_hash_key(key)
        self.queues[index].put(task)
        if return_result:
            return task.future
        else:
            return None
