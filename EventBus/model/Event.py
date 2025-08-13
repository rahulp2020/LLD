from dataclasses import dataclass
import uuid
import time


@dataclass(frozen=True)
class Event:
    id: str
    payload: dict
    timestamp: float

    @classmethod
    def create(cls, payload: dict):
        return cls(
            id=str(uuid.uuid4()),
            payload=payload,
            timestamp=time.time()
        )
