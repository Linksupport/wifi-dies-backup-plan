from pathlib import Path

LINE = (
    "When the Wi-Fi dies, I will put the router in time-out and question it "
    "under a desk lamp until it names the password."
)


def main():
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / "entry.txt"
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        path = out_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
