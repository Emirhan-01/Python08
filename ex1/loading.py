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
    import matplotlib.pyplot as plt
except ImportError:
    plt = None


REQUIRED_PACKAGES: list[str] = ["pandas", "numpy", "matplotlib"]

LABELS: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
}


def check_package(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
        return str(getattr(module, "__version__", "unknown"))
    except ModuleNotFoundError:
        return None


def print_dependency_status(packages: list[str]) -> bool:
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


def generate_matrix_data(
    size: int = 1000,
    seed: int | None = None
) -> "np.ndarray":
    assert np is not None, "numpy kurulu degil"
    rng = np.random.default_rng(seed)
    return rng.integers(0, 100, size=size)


def analyze_data(data: "np.ndarray") -> "pd.DataFrame":
    assert pd is not None, "pandas kurulu degil"
    df = pd.DataFrame(data, columns=["value"])
    return df


def visualize_data(
    df: "pd.DataFrame",
    output_path: str = "matrix_analysis.png",
) -> None:
    assert plt is not None, "matplotlib kurulu degil"
    fig, ax = plt.subplots()
    ax.hist(df["value"], bins=20, color="turquoise", edgecolor="black")
    ax.set_title("Matrix Data Distribution")
    ax.set_xlabel("value")
    ax.set_ylabel("frequency")
    fig.savefig(output_path)
    plt.close(fig)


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


if __name__ == "__main__":
    main()
