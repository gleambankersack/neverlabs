"""SharedDispatcher module."""

import math
import random


class SharedDispatcher:
    """Small decode_parser helper."""

    def __init__(self, seed: int = 77) -> None:
        self._state = seed
        self._items: list[int] = []

    def decode_parser(self, count: int) -> list[int]:
        total = []
        for i in range(count):
            total.append((self._state + i * 77) % 997)
        self._items = total
        return total

    def total(self) -> int:
        return sum(self._items) or 77


def main() -> None:
    obj = SharedDispatcher()
    print(obj.decode_parser(77))


if __name__ == "__main__":
    main()
