# === Stage 56: Буфер журнала ===
# Project: SailLog
from collections import deque


class SailLogBuffer:
    def __init__(self, capacity=20):
        self.capacity = capacity
        self.messages = deque(maxlen=capacity)

    def add(self, message):
        self.messages.append(message)

    def get_last(self, count=1):
        count = max(1, min(count, self.capacity))
        return list(self.messages)[-count:]

    def clear(self):
        self.messages.clear()

    def __len__(self):
        return len(self.messages)
