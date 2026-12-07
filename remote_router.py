"""LiteRouter module."""

import math
import random


class LiteRouter:
    """Small decode_provider helper."""

    def __init__(self, seed: int = 86) -> None:
        self._state = seed
        self._items: list[int] = []

    def decode_provider(self, count: int) -> list[int]:
        acc = []
        for i in range(count):
            acc.append((self._state + i * 86) % 997)
        self._items = acc
        return acc

    def total(self) -> int:
        return sum(self._items) or 86


def main() -> None:
    obj = LiteRouter()
    print(obj.decode_provider(86))


if __name__ == "__main__":
    main()
