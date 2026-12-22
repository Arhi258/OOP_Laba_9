
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# С использованием многопоточности для заданного значения x необходимо
# организовать конвейер, в котором сначала в отдельном потоке вычисляется
# значение первой функции, после чего результаты вычисления должны передаваться
# второй функции, вычисляемой в отдельном потоке. Потоки для вычисления
# значений двух функций должны запускаться одновременно. Значения сумм рядов
# должны быть вычислены с точностью ε = 10⁻⁷.
#
# Вариант 5:
# S = Σ(n=0..∞) (-1)ⁿx²ⁿ / (2n)! = 1 - x²/2! + x⁴/4! - ...
# x = 0,3; y = cos(x).

from tasks.task_1.pipeline.module import CosinePipeline


def main() -> None:
    pipeline = CosinePipeline(x=0.3, epsilon=1e-7)
    first_result, second_result = pipeline.run()

    print(f"x = {pipeline.x}")
    print(f"Точность = {pipeline.epsilon}")
    print(f"Результат первой функции = {first_result:.12f}")
    print(f"Результат второй функции = {second_result:.12f}")


if __name__ == "__main__":
    main()
