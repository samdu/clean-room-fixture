"""A counter keyed by arbitrary hashable values, with an optional ceiling that
clamps each key's total so a runaway producer cannot grow one bucket forever."""


class Counter:
    def __init__(self, ceiling=None):
        self._totals = {}
        self._ceiling = ceiling

    def bump(self, key, by=1):
        # Clamp at the ceiling rather than raising, because callers in hot loops
        # would rather lose precision than crash on an overflowing bucket.
        total = self._totals.get(key, 0) + by
        if self._ceiling is not None:
            total = min(total, self._ceiling)
        self._totals[key] = total
        return total

    def snapshot(self):
        return dict(self._totals)
