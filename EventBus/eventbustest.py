import time

from EventBus.eventbus import EventBus
from EventBus.model import Event
from EventBus.model import Topic


def main():
    event_bus = EventBus()

    topic1 = Topic.create("Topic331")

    topic2 = Topic.create("Tc3332")

    topic3 = Topic.create("Topic32534")

    topic4 = Topic.create("Topic42454")

    event_bus.publish(topic1, Event.create({"name": "rahhul", "status": "paid"}))

    event_bus.publish(topic1, Event.create({"name": "rahhul2", "status": "paid"}))

    event_bus.publish(topic2, Event.create({"name": "rahhul3", "status": "paid"}))

    event_bus.publish(topic3, Event.create({"name": "rahhul4", "status": "paid"}))

    event_bus.publish(topic3, Event.create({"name": "rahhul4", "status": "paid"}))

    event_bus.publish(topic4, Event.create({"name": "rahhul7", "status": "paid"}))

    event_bus.publish(topic4, Event.create({"name": "rahhul5", "status": "paid"}))

    time.sleep(2)

    for topic, events in event_bus.eventbus.items():
        print(f"\nTopic: {topic.name}")
        for event in events:
            print(f"  ID: {event.id}, Payload: {event.payload}")


main()
