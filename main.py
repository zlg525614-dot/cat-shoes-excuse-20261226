"""Cat-on-shoes excuse, final wording: one judged line to disk."""

import os

CAT_HOSTAGE_EXCUSE = "Missing the 9am—I swore last night I'd be early, but my cat sat on my now-warm shoes, won't blink, and leans heavier every time I tug a lace."
CAT_OUTPUT_FILE = "/output/entry.txt"


def deliver_cat_excuse() -> None:
    os.makedirs(os.path.dirname(CAT_OUTPUT_FILE), exist_ok=True)
    with open(CAT_OUTPUT_FILE, "w", encoding="utf-8") as cat_handle:
        cat_handle.write(CAT_HOSTAGE_EXCUSE)


if __name__ == "__main__":
    deliver_cat_excuse()
