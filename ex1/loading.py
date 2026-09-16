from importlib import import_module
import numpy as np


def check_packages(name: str) -> str | None:
    try:
        module = import_module(name)
        return module.__version__
    except ModuleNotFoundError:
        return None


def generate_data() -> np.ndarray:
    data = np.random.seed(42)
    return data


if __name__ == "__main__":
    check_packages("pandas")
