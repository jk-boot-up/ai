"""Forecasting by hand: yesterday, the same day last week, and a smoothed level, trend and week (Holt-Winters)."""

from dataclasses import dataclass

import numpy as np

WEEK = 7


def same_as_last_week(sales: np.ndarray, days: int) -> np.ndarray:
    """The simplest good forecast: each day is like the same day a week ago."""
    return np.array([sales[len(sales) - WEEK + d % WEEK] for d in range(days)], dtype=float)


def smooth(sales: np.ndarray, trust: float) -> np.ndarray:
    """After each day, the level moves a part of the way towards what really happened."""
    level = [float(sales[0])]
    for value in sales[1:]:
        level.append(level[-1] + trust * (value - level[-1]))
    return np.array(level)


@dataclass
class Forecaster:
    """Remembers a level, a trend for each day, and seven additions for the days of the week. All three are smoothed. O(1) work for each new day."""

    level_trust: float = 0.2
    trend_trust: float = 0.05
    week_trust: float = 0.2

    def fit(self, sales: np.ndarray) -> Forecaster:
        first, second = sales[:WEEK], sales[WEEK : 2 * WEEK]
        self.level = float(first.mean())
        self.trend = float((second.mean() - first.mean()) / WEEK)
        self.week = [float(v - self.level) for v in first]
        self.day = 0
        self.said = []
        for value in sales:
            self.said.append(self.ahead(1))
            self.learn(float(value))
        return self

    def learn(self, value: float) -> None:
        """One new day: correct the level, the trend, and this day of the week."""
        d = self.day % WEEK
        before = self.level
        self.level = self.level_trust * (value - self.week[d]) + (1 - self.level_trust) * (self.level + self.trend)
        self.trend = self.trend_trust * (self.level - before) + (1 - self.trend_trust) * self.trend
        self.week[d] = self.week_trust * (value - self.level) + (1 - self.week_trust) * self.week[d]
        self.day += 1

    def ahead(self, days: int) -> float:
        """The forecast for this many days ahead."""
        return self.level + days * self.trend + self.week[(self.day + days - 1) % WEEK]


def wrong_by(said: np.ndarray, truth: np.ndarray) -> float:
    return float(np.abs(np.asarray(said) - truth).mean())


def rolling_exam(sales: np.ndarray, forecast, start: int, days: int = WEEK) -> float:
    """Stands at many days in the past, only knows what came before, and forecasts the next days each time."""
    marks = [wrong_by(forecast(sales[:t], days), sales[t : t + days]) for t in range(start, len(sales) - days + 1, days)]
    return float(np.mean(marks))
