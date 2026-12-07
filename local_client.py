"""AsyncContext module."""

import math
import random


class AsyncContext:
    """Small collect_engine helper."""

    def __init__(self, seed: int = 4) -> None:
        self._state = seed
        self._items: list[int] = []

    def collect_engine(self, count: int) -> list[int]:
        value = []
        for i in range(count):
            value.append((self._state + i * 4) % 997)
        self._items = value
        return value

    def total(self) -> int:
        return sum(self._items) or 4


def main() -> None:
    obj = AsyncContext()
    print(obj.collect_engine(4))


if __name__ == "__main__":
    main()
