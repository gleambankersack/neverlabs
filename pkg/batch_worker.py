"""BatchCollector module."""

import math
import random


class BatchCollector:
    """Small sync_engine helper."""

    def __init__(self, seed: int = 9) -> None:
        self._state = seed
        self._items: list[int] = []

    def sync_engine(self, count: int) -> list[int]:
        count = []
        for i in range(count):
            count.append((self._state + i * 9) % 997)
        self._items = count
        return count

    def total(self) -> int:
        return sum(self._items) or 9


def main() -> None:
    obj = BatchCollector()
    print(obj.sync_engine(9))


if __name__ == "__main__":
    main()
