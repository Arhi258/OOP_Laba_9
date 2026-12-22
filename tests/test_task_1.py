
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math

import pytest

from tasks.task_1.main import main
from tasks.task_1.pipeline.module import CosinePipeline


def test_calculate_series() -> None:
    pipeline = CosinePipeline(0.3, 1e-7)

    assert abs(pipeline.calculate_series(0.3) - math.cos(0.3)) < 1e-7


def test_pipeline_results() -> None:
    pipeline = CosinePipeline(0.3, 1e-7)

    first, second = pipeline.run()

    assert abs(first - math.cos(0.3)) < 1e-7
    assert abs(second - math.cos(first)) < 1e-7


def test_pipeline_at_zero() -> None:
    pipeline = CosinePipeline(0.0, 1e-7)

    first, second = pipeline.run()

    assert first == 1.0
    assert abs(second - math.cos(1.0)) < 1e-7


def test_pipeline_can_run_twice() -> None:
    pipeline = CosinePipeline(0.3, 1e-7)

    assert pipeline.run() == pipeline.run()


@pytest.mark.parametrize("x", [math.inf, -math.inf, math.nan])
def test_invalid_x(x: float) -> None:
    with pytest.raises(ValueError):
        CosinePipeline(x, 1e-7)


@pytest.mark.parametrize("epsilon", [0.0, -1.0, math.inf, math.nan])
def test_invalid_epsilon(epsilon: float) -> None:
    with pytest.raises(ValueError):
        CosinePipeline(0.3, epsilon)


def test_main_output(capsys: pytest.CaptureFixture[str]) -> None:
    main()

    output = capsys.readouterr().out
    assert "Результат первой функции" in output
    assert "Результат второй функции" in output
