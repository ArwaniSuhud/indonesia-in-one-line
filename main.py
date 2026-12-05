import os

os.umask(0o022)

LINE = (
    "At dawn on Mount Bromo, watch the sun pour gold across a sea of mist "
    "while sulphur smoke curls from the crater below, then ride down through "
    "the ash fields for smoky sate and sweet tea before the crowds wake."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
