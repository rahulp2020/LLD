from dataclasses import dataclass
import uuid


@dataclass(frozen=True)
class Topic:
    id: str
    name: str

    @classmethod
    def create(cls, name: str):
        return cls(id=str(uuid.uuid4()), name=name)
