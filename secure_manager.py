"""DynamicManager module."""

import math
import random


class DynamicManager:
    """Small build_context helper."""

    def __init__(self, seed: int = 7) -> None:
        self._state = seed
        self._items: list[int] = []

    def build_context(self, count: int) -> list[int]:
        total = []
        for i in range(count):
            total.append((self._state + i * 7) % 997)
        self._items = total
        return total

    def total(self) -> int:
        return sum(self._items) or 7


def main() -> None:
    obj = DynamicManager()
    print(obj.build_context(7))


if __name__ == "__main__":
    main()
