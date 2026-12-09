import os

# Revised: a third beat (muting the alert) makes the escalation land.
LINE = (
    "Deploying: I fixed the flaky test by deleting it, the slow query "
    "by caching the error, and the alert by muting it."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
