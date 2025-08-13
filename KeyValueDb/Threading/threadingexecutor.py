import random

from KeyValueDb.LockRetry.lockretry import ThreadingException
from KeyValueDb.Threading.task import Task
import queue
import threading


class ThreadingExecutor:
    def __init__(self, num_thread):
        self.num_thread = num_thread
        self.thread = []
        self.queue = [queue.Queue() for _ in range(self.num_thread)]

        for i in range(self.num_thread):
            t = threading.Thread(target=self._worker, args=(i,))
            t.daemon = True
            t.start()
            self.thread.append(t)

    def _worker(self, thread_id):
        q = self.queue[thread_id]
        while True:
            try:
                task = q.get()
                if task:
                    print(f"thread_id - {thread_id}")
                    task.run()
                    print(f"thread_id - {thread_id} - after running task ")
                    q.task_done()
                else:
                    break
            except ThreadingException as e:
                raise f"exception in thread id - {thread_id}"

    def index_fun(self):
        return random.randint(0, self.num_thread-1)

    def submit(self, fun, *args, **kwargs):
        task = Task(fun, args=args, kwargs=kwargs)
        index = self.index_fun()
        self.queue[index].put(task)
        return task.future
