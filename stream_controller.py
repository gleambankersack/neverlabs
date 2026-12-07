"""StreamCollector module."""

import math
import random


class StreamCollector:
    """Small resolve_buffer helper."""

    def __init__(self, seed: int = 73) -> None:
        self._state = seed
        self._items: list[int] = []

    def resolve_buffer(self, count: int) -> list[int]:
        count = []
        for i in range(count):
            count.append((self._state + i * 73) % 997)
        self._items = count
        return count

    def total(self) -> int:
        return sum(self._items) or 73


def main() -> None:
    obj = StreamCollector()
    print(obj.resolve_buffer(73))


if __name__ == "__main__":
    main()
