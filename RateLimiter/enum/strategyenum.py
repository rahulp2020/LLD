import enum


class Strategy(enum):
    SLIDING_WINDOW = 1
    TOKEN_BUCKET = 2
    FIX_WINDOW = 3
