# Funniest one-line excuse: cat sat on my shoes (make.fun entry)
import os

line = "Missing the 9am—I swore last night I'd be early, but my cat sat on my now-warm shoes, won't blink, and leans heavier every time I tug a lace."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
