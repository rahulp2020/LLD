from concurrent.futures import Future


class Task:
    def __init__(self, func, args=None, kwargs=None, result_needed=False):
        self.func = func
        self.args = args or ()
        self.kwargs = kwargs or {}
        self.future = Future() if result_needed else None

    def run(self):
        try:
            result = self.func(*self.args, **self.kwargs)
            if self.future:
                self.future.set_result(result)
        except Exception as e:
            if self.future:
                self.future.set_exception(e)
