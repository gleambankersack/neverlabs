"""CoreBuffer module."""

import math
import random


class CoreBuffer:
    """Small load_dispatcher helper."""

    def __init__(self, seed: int = 77) -> None:
        self._state = seed
        self._items: list[int] = []

    def load_dispatcher(self, count: int) -> list[int]:
        total = []
        for i in range(count):
            total.append((self._state + i * 77) % 997)
        self._items = total
        return total

    def total(self) -> int:
        return sum(self._items) or 77


def main() -> None:
    obj = CoreBuffer()
    print(obj.load_dispatcher(77))


if __name__ == "__main__":
    main()
