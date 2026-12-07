"""StreamCollector module."""

import math
import random


class StreamCollector:
    """Small parse_controller helper."""

    def __init__(self, seed: int = 10) -> None:
        self._state = seed
        self._items: list[int] = []

    def parse_controller(self, count: int) -> list[int]:
        total = []
        for i in range(count):
            total.append((self._state + i * 10) % 997)
        self._items = total
        return total

    def total(self) -> int:
        return sum(self._items) or 10


def main() -> None:
    obj = StreamCollector()
    print(obj.parse_controller(10))


if __name__ == "__main__":
    main()
