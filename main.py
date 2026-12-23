import os

LINE = (
    "Maya left me at 1% to film her ex's wedding toast, so I died "
    "mid-vow and the whole chapel thinks she objected."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    return path


if __name__ == "__main__":
    main()
