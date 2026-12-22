
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
from queue import Queue
from threading import Barrier, Thread


class CosinePipeline:
    def __init__(self, x: float, epsilon: float) -> None:
        if not math.isfinite(x):
            raise ValueError("x должен быть конечным числом")
        if not math.isfinite(epsilon) or epsilon <= 0:
            raise ValueError("epsilon должен быть положительным конечным числом")

        self.x = x
        self.epsilon = epsilon

    def calculate_series(self, x: float) -> float:
        total = 0.0
        term = 1.0
        n = 0

        while abs(term) >= self.epsilon:
            total += term
            n += 1
            term *= -(x * x) / ((2 * n - 1) * (2 * n))

        return total

    def run(self) -> tuple[float, float]:
        barrier = Barrier(2)
        intermediate: Queue[float] = Queue()
        results: Queue[tuple[float, float]] = Queue()

        def first_stage() -> None:
            barrier.wait()
            value = self.calculate_series(self.x)
            intermediate.put(value)

        def second_stage() -> None:
            barrier.wait()
            first_value = intermediate.get()
            second_value = self.calculate_series(first_value)
            results.put((first_value, second_value))

        first_thread = Thread(target=first_stage)
        second_thread = Thread(target=second_stage)

        first_thread.start()
        second_thread.start()

        first_thread.join()
        second_thread.join()

        return results.get()
