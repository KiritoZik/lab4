import logging
import logging.config
import typer
from typing_extensions import Annotated
from typer import Option, Typer
from src.simulation.runner import run_simulation
from src.common.config import LOGGING_CONFIG


app = Typer()

logging.config.dictConfig(LOGGING_CONFIG)


@app.command()
def main(
    steps: Annotated[int, Option("--steps", "-st", help="Количество шагов симуляции")] = 20,
    seed: Annotated[int, Option("--seed", "-se", help="Seed для генератора случайных чисел")] = -1
) -> None:
    """
    Главная функция приложения, запускающая симуляцию работы библиотеки
    :param steps: количество шагов симуляции
    :param seed: seed для генератора случайных чисел, -1 означает случайный seed
    :return: None
    """

    print("Запуск симуляции библиотеки...\n")
    run_simulation(steps=steps, seed=seed)


if __name__ == "__main__":
    app()