"""Remembers a value for a short time, so that slow work is not repeated."""

import time
from collections.abc import Callable


class TimedCache[Value]:
    def __init__(self, seconds: float, clock: Callable[[], float] = time.monotonic) -> None:
        self._seconds = seconds
        self._clock = clock
        self._saved: dict[str, tuple[float, Value]] = {}

    def get(self, key: str, load: Callable[[], Value]) -> Value:
        """Return the saved value, or load it again when it is too old."""
        now = self._clock()
        if key in self._saved:
            saved_at, value = self._saved[key]
            if now - saved_at <= self._seconds:
                return value
        value = load()
        self._saved[key] = (now, value)
        return value
