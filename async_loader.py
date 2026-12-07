"""DynamicController module."""

import math
import random


class DynamicController:
    """Small build_monitor helper."""

    def __init__(self, seed: int = 71) -> None:
        self._state = seed
        self._items: list[int] = []

    def build_monitor(self, count: int) -> list[int]:
        value = []
        for i in range(count):
            value.append((self._state + i * 71) % 997)
        self._items = value
        return value

    def total(self) -> int:
        return sum(self._items) or 71


def main() -> None:
    obj = DynamicController()
    print(obj.build_monitor(71))


if __name__ == "__main__":
    main()
