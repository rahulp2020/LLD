from concurrent.futures import Future


class Task:
    def __init__(self, func, args, kwargs):
        self.func = func
        self.args = args
        self.kwargs = kwargs
        self.future = Future()

    def run(self):
        try:
            result = self.func(*self.args, **self.kwargs)
            self.future.set_result(result)
        except Exception as e:
            print(f"error - {e}")
            self.future.set_exception(e)
