"""AtomicGateway module."""

import math
import random


class AtomicGateway:
    """Small encode_session helper."""

    def __init__(self, seed: int = 43) -> None:
        self._state = seed
        self._items: list[int] = []

    def encode_session(self, count: int) -> list[int]:
        count = []
        for i in range(count):
            count.append((self._state + i * 43) % 997)
        self._items = count
        return count

    def total(self) -> int:
        return sum(self._items) or 43


def main() -> None:
    obj = AtomicGateway()
    print(obj.encode_session(43))


if __name__ == "__main__":
    main()
