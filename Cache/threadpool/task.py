from concurrent.futures import Future


class Task:
    def __init__(self, func, args=None, kwargs=None):
        self.func = func
        self.args = args or ()
        self.kwargs = kwargs or {}
        self.future = Future()

    def run(self):
        try:
            result = self.func(*self.args, **self.kwargs)
            self.future.set_result(result)
        except Exception as e:
            self.future.set_exception(str(e))
