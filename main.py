import os

TEXT = "ERROR 410: Laptop gone. The Wi-Fi password dies with me."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate_length(text):
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")


def main():
    validate_length(TEXT)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
