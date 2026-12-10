import os

JOKE = (
    "When HR said bring your whole self to work, I brought my laundry, "
    "my overdraft, and a thermostat opinion, and by Friday there was a "
    "policy with my name in the examples."
)


def main():
    joke = JOKE.strip()
    assert 1 <= len(joke) <= 199, "entry must be 1-199 characters"
    assert joke.endswith(".") and joke.count(".") == 1, "one sentence only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(joke + "\n")


if __name__ == "__main__":
    main()
