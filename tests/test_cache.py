from sample_shop.cache import TimedCache


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_value_is_loaded_again_when_it_is_too_old() -> None:
    clock = FakeClock()
    cache: TimedCache[int] = TimedCache(seconds=60, clock=clock)
    values = iter([1, 2])

    assert cache.get("rate", lambda: next(values)) == 1
    clock.now = 59.0
    assert cache.get("rate", lambda: next(values)) == 1
    clock.now = 60.0
    assert cache.get("rate", lambda: next(values)) == 2


def test_each_key_has_its_own_value() -> None:
    cache: TimedCache[str] = TimedCache(seconds=60)

    assert cache.get("a", lambda: "first") == "first"
    assert cache.get("b", lambda: "second") == "second"
