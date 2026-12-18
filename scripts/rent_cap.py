"""Dubai rent-increase cap under Decree 43/2013: maximum increase from current rent vs the index average."""
import argparse

BANDS = [(10, 0), (20, 5), (30, 10), (40, 15)]


def cap(current, index):
    if index <= 0:
        raise SystemExit("index rent must be positive")
    below = (index - current) / index * 100
    if below <= 10:
        pct = 0
    elif below <= 20:
        pct = 5
    elif below <= 30:
        pct = 10
    elif below <= 40:
        pct = 15
    else:
        pct = 20
    return below, pct, current * (1 + pct / 100)


def main():
    ap = argparse.ArgumentParser(description=__doc__ + " Use the DLD Smart Rental Index value for the index. Not legal advice.")
    ap.add_argument("--current", type=float, help="current annual rent, AED")
    ap.add_argument("--index", type=float, help="average annual rent for similar units from the DLD index, AED")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        assert cap(80000, 100000)[1] == 5 and abs(cap(80000, 100000)[2] - 84000) < 1e-9
        assert cap(95000, 100000)[1] == 0
        assert cap(55000, 100000)[1] == 20
        assert cap(110000, 100000)[1] == 0
        print("selftest ok: 80,000 vs index 100,000 -> max 5% (84,000)"); return
    if a.current is None or a.index is None:
        ap.error("give --current and --index (or --selftest)")
    below, pct, new = cap(a.current, a.index)
    if below < 0:
        print(f"Current rent is {-below:.1f}% ABOVE the index: no increase allowed.")
    else:
        print(f"Current rent is {below:.1f}% below the index -> maximum increase {pct}% (to AED {new:,.0f}).")
    print("Landlord must give 90 days' written notice before expiry. Confirm with the DLD calculator. Dubai only; Abu Dhabi has a 0% freeze since 2 June 2026.")


if __name__ == "__main__":
    main()
