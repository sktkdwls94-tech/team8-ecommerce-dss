from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
OUT_DIR = Path(__file__).resolve().parent / "outputs"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def main() -> None:
    files = sorted(DATA_DIR.rglob("*"))
    files = [f for f in files if f.is_file()]
    print(f"Found {len(files)} files under {DATA_DIR}")
    for f in files[:20]:
        print(" -", f.relative_to(BASE_DIR))

if __name__ == "__main__":
    main()
