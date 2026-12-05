import os

ENTRY = (
    "ETH closes Dec 6 near $1,240, sweeping the $1,215\u2013$1,258 "
    "liquidation cluster. RSI 16 is the trap, not the signal: 274,800 ETH "
    "of whale loans liquidated on Dec 5, and the next cluster sits just "
    "$80 below spot with weekend liquidity too thin to absorb it. The "
    "bounce to $1,400 already failed; the cascade is still running. Wrong "
    "if ETH reclaims $1,434, the pivot \u2014 a close above it means the "
    "forced selling is done."
)


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(text) <= 600:
        raise ValueError("entry must be 1-600 characters")
    return text


def check_price_call(text):
    """Entry must carry a concrete price call (a $ amount near the close)."""
    if "$1,240" not in text:
        raise ValueError("entry must state the price call ($1,240)")
    return text


def check_invalidation(text):
    """Entry must carry an explicit invalidation level (the pivot)."""
    if "$1,434" not in text or "pivot" not in text:
        raise ValueError("entry must state the invalidation level ($1,434 pivot)")
    return text


def main():
    entry = validate(ENTRY)
    entry = check_price_call(entry)
    entry = check_invalidation(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
