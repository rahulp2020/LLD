import time
from dataclasses import dataclass, field


@dataclass
class Request:
    user_id: str
    requested_time: float = field(default=time.time())
