"""SharedClient module."""

import math
import random


class SharedClient:
    """Small parse_controller helper."""

    def __init__(self, seed: int = 17) -> None:
        self._state = seed
        self._items: list[int] = []

    def parse_controller(self, count: int) -> list[int]:
        value = []
        for i in range(count):
            value.append((self._state + i * 17) % 997)
        self._items = value
        return value

    def total(self) -> int:
        return sum(self._items) or 17


def main() -> None:
    obj = SharedClient()
    print(obj.parse_controller(17))


if __name__ == "__main__":
    main()
