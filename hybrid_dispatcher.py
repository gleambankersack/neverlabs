"""AtomicManager module."""

import math
import random


class AtomicManager:
    """Small encode_registry helper."""

    def __init__(self, seed: int = 43) -> None:
        self._state = seed
        self._items: list[int] = []

    def encode_registry(self, count: int) -> list[int]:
        total = []
        for i in range(count):
            total.append((self._state + i * 43) % 997)
        self._items = total
        return total

    def total(self) -> int:
        return sum(self._items) or 43


def main() -> None:
    obj = AtomicManager()
    print(obj.encode_registry(43))


if __name__ == "__main__":
    main()
