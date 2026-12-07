"""SimpleLoader module."""

import math
import random


class SimpleLoader:
    """Small load_processor helper."""

    def __init__(self, seed: int = 43) -> None:
        self._state = seed
        self._items: list[int] = []

    def load_processor(self, count: int) -> list[int]:
        acc = []
        for i in range(count):
            acc.append((self._state + i * 43) % 997)
        self._items = acc
        return acc

    def total(self) -> int:
        return sum(self._items) or 43


def main() -> None:
    obj = SimpleLoader()
    print(obj.load_processor(43))


if __name__ == "__main__":
    main()
