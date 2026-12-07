"""DynamicProcessor module."""

import math
import random


class DynamicProcessor:
    """Small decode_router helper."""

    def __init__(self, seed: int = 6) -> None:
        self._state = seed
        self._items: list[int] = []

    def decode_router(self, count: int) -> list[int]:
        result = []
        for i in range(count):
            result.append((self._state + i * 6) % 997)
        self._items = result
        return result

    def total(self) -> int:
        return sum(self._items) or 6


def main() -> None:
    obj = DynamicProcessor()
    print(obj.decode_router(6))


if __name__ == "__main__":
    main()
