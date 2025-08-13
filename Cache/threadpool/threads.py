import random
import queue
import threading
from Cache.threadpool.task import Task


class ThreadPool:
    def __init__(self, pool_count):
        self.num_thread = pool_count
        self.queues = [queue.Queue() for _ in range(self.num_thread)]
        self.threads = []

        for i in range(self.num_thread):
            t1 = threading.Thread(target=self._worker, args=(i,))
            t1.daemon = True
            t1.start()
            self.threads.append(t1)

    def _worker(self, thread_id):
        q = self.queues[thread_id]
        print(f"thread {thread_id}")
        try:
            while True:
                print(f"running task")
                task = q.get()
                if not task:
                    break
                task.run()
                q.task_done()
        except Exception as e:
            return f"error {str(e)}"

    def submit(self, func, *args, **kwargs):
        task = Task(func, args, kwargs)
        index = random.randint(0, self.num_thread - 1)
        self.queues[index].put(task)
        return task.future
