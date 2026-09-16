from __future__ import annotations

import importlib
import sys

try:
    import numpy as np
except ImportError:
    np = None

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    plt = None

try:
    import requests
except ImportError:
    requests = None


REQUIRED_PACKAGES: list[str] = ["pandas", "numpy", "requests", "matplotlib"]

LABELS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "requests": "Network access ready",
    "matplotlib": "Visualization ready",
}


def check_package(name: str) -> str | None:
    """Paketi import etmeden dene, kuruluysa versiyonunu dondur."""
    try:
        module = importlib.import_module(name)
        return str(getattr(module, "__version__", "unknown"))
    except ModuleNotFoundError:
        return None


def print_dependency_status(packages: list[str]) -> bool:
    """Her paketin durumunu basar, hepsi kuruluysa True doner."""
    all_ok = True
    for name in packages:
        version = check_package(name)
        if version is None:
            all_ok = False
            print(f"[MISSING] {name} - not installed")
        else:
            label = LABELS.get(name, "ready")
            print(f"[OK] {name} ({version}) - {label}")
    return all_ok


def generate_matrix_data(size: int = 1000) -> "np.ndarray":
    """numpy ile rastgele 'Matrix data' uretir (hardcoded liste/range yok)."""
    assert np is not None, "numpy kurulu degil"
    return np.random.randint(0, 100, size=size)


def analyze_data(data: "np.ndarray") -> "pd.DataFrame":
    """Veriyi pandas DataFrame'e cevirir ve ozet istatistik hazirlar."""
    assert pd is not None, "pandas kurulu degil"
    df = pd.DataFrame(data, columns=["value"])
    return df


def visualize_data(df: "pd.DataFrame", output_path: str = "matrix_analysis.png") -> None:
    """DataFrame'i histogram olarak gorsellestirip dosyaya kaydeder."""
    assert plt is not None, "matplotlib kurulu degil"
    fig, ax = plt.subplots()
    ax.hist(df["value"], bins=40, color="red", edgecolor="black")
    ax.set_title("Matrix Data Distribution")
    ax.set_xlabel("value")
    ax.set_ylabel("frequency")
    fig.savefig(output_path)
    plt.close(fig)


def compare_pip_poetry() -> None:
    """pip ve Poetry arasindaki bagimlilik yonetimi farkini ozetler."""
    print("\nDependency management comparison:")
    print("  pip    -> requirements.txt, manual venv, no lock file by default")
    print("  Poetry -> pyproject.toml, auto venv + poetry.lock for reproducibility")


def main() -> None:
    print("LOADING STATUS: Loading programs...\n")
    print("Checking dependencies:")
    all_ok = print_dependency_status(REQUIRED_PACKAGES)

    if not all_ok:
        print("\nSome dependencies are missing.")
        print("Install with pip:    pip install -r requirements.txt")
        print("Install with Poetry: poetry install")
        sys.exit(1)

    print("\nAnalyzing Matrix data...")
    data = generate_matrix_data()
    print(f"Processing {len(data)} data points...")

    df = analyze_data(data)

    print("Generating visualization...")
    visualize_data(df)

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")

    compare_pip_poetry()


if __name__ == "__main__":
    main()
