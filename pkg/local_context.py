"""StreamCollector module."""

import math
import random


class StreamCollector:
    """Small sync_parser helper."""

    def __init__(self, seed: int = 37) -> None:
        self._state = seed
        self._items: list[int] = []

    def sync_parser(self, count: int) -> list[int]:
        acc = []
        for i in range(count):
            acc.append((self._state + i * 37) % 997)
        self._items = acc
        return acc

    def total(self) -> int:
        return sum(self._items) or 37


def main() -> None:
    obj = StreamCollector()
    print(obj.sync_parser(37))


if __name__ == "__main__":
    main()
