"""Bitcoin Price Tomorrow: One Number, One Reason.

Assembles a single-line entry: one exact BTC price in USD plus one
sentence of reasoning. Deterministic, stdlib only, no network, no
external file reads.
"""

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

# Named constants for the call, grouped as one call record.
CALL = {
    "price_usd": 45891,
    "recent_low_usd": 42182,
    "prior_daily_close_usd": 45365,
}


def format_price(amount_usd):
    """Format a USD amount with thousands separators, e.g. 45891 -> $45,891."""
    return "${:,}".format(amount_usd)


def build_reasoning(low, prior_close):
    """The one sentence of reasoning, naming concrete levels."""
    return (
        "short-covering squeeze off the {} low reclaims the {} "
        "prior daily close as resistance-turned-support.".format(
            low, prior_close
        )
    )


def build_entry_line():
    """Assemble the single-line entry from the named constants."""
    price = format_price(CALL["price_usd"])
    low = format_price(CALL["recent_low_usd"])
    prior_close = format_price(CALL["prior_daily_close_usd"])
    return "{} \u2014 {}".format(price, build_reasoning(low, prior_close))


def validate_entry_line(line):
    """The entry must be a single line of 1-280 characters."""
    if not line:
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is {} chars, over the {}-char limit".format(
                len(line), MAX_CHARS
            )
        )


def write_entry(line):
    """Write the line plus a newline to /output/entry.txt, best-effort."""
    try:
        import os

        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        # A read-only repo or missing /output must not break the run.
        pass


def main():
    line = build_entry_line()
    validate_entry_line(line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
