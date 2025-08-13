from EventBus.model import Event
from EventBus.model import Topic
from EventBus.utils.Threadexecutor import ThreadExecutor
from EventBus.retry.Retry import PeriodicRetry


class EventBus:
    def __init__(self):
        self.eventbus: dict[Topic, list[Event]] = dict()
        self.executor = ThreadExecutor()
        self.PeriodicRetry = PeriodicRetry()

    def _publish_to_event_bus(self, topic: Topic, event: Event):
        if topic not in self.eventbus:
            self.eventbus[topic] = []
        self.eventbus[topic].append(event)

    def publish(self, topic: Topic, event: Event):
        def task():
            self.PeriodicRetry.execute(self._publish_to_event_bus, topic, event)
        # def task():
        #     self._publish_to_event_bus(topic,event)
        result = self.executor.submit(func=task, key=topic.name)
