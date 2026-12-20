import os

LINE = (
    "I'm out until Monday. Urgent? Call Dave in Finance (ext. 214). "
    "Nobody told Dave. He's eating a sandwich like a man "
    "whose week is still his own."
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except Exception:
            pass


if __name__ == "__main__":
    write_entry()
