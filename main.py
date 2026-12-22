import os

LINE = (
    "I'm at 3%, so quickly: yes, you look great, no, don't text him back, "
    "and tell my charger I forgive her for leaving me."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
