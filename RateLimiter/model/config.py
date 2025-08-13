from dataclasses import dataclass


@dataclass
class Config:
    key = "user_id"
    limit = 100
    time_limit = 1
    token_rate = 100
