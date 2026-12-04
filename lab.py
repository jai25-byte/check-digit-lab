"""Barcode and Card Number Validator Lab.

Usage:
  python3 lab.py                 full report: every algorithm vs every typing mistake
  python3 lab.py 79927398713     check one number and test mistakes on it
  python3 lab.py test            run the self-tests
"""
import random
import sys

# ---------- 1. Check-digit algorithms: each takes the body (string of digits) and returns the check digit ----------

def luhn(body):  # bank cards, IMEI
    total = 0
    for i, d in enumerate(reversed(body)):
        n = int(d)
        if i % 2 == 0:  # double every second digit, starting from the right
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return str((10 - total % 10) % 10)


def ean13(body):  # product barcodes: weights 1,3,1,3... from the left
    total = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(body))
    return str((10 - total % 10) % 10)


def isbn10(body):  # old book numbers: weights 10,9,...,2, mod 11 (10 is written as X)
    total = sum(int(d) * (10 - i) for i, d in enumerate(body))
    c = (11 - total % 11) % 11
    return "X" if c == 10 else str(c)


# Verhoeff (Aadhaar): built on the symmetry group of a pentagon, so no weights repeat
_D = [[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],
      [4,0,1,2,3,9,5,6,7,8],[5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],
      [8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]]
_P = [[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],
      [9,4,5,3,1,2,6,8,7,0],[4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]]
_INV = [0,4,3,2,1,5,6,7,8,9]

def verhoeff(body):
    c = 0
    for i, d in enumerate(reversed(body)):
        c = _D[c][_P[(i + 1) % 8][int(d)]]
    return str(_INV[c])


# name -> (function, length of the full number including the check digit)
ALGORITHMS = {
    "Luhn (cards)": (luhn, 16),
    "EAN-13 (barcodes)": (ean13, 13),
    "ISBN-10 (books)": (isbn10, 10),
    "Verhoeff (Aadhaar)": (verhoeff, 12),
}


def is_valid(algo, number):
    """A number is valid when its last character equals the check digit computed from the rest."""
    body, check = number[:-1], number[-1]
    if not body.isdigit():  # e.g. an ISBN 'X' that a mistake moved into the middle
        return False
    return algo(body) == check


def make_valid(algo, length, rng):
    body = "".join(rng.choice("0123456789") for _ in range(length - 1))
    return body + algo(body)


# ---------- 2. Typing-mistake simulators: each yields every possible mistyped version of a number ----------

def wrong_digit(num):  # 1234 -> 1284
    for i in range(len(num)):
        for d in "0123456789":
            if d != num[i]:
                yield num[:i] + d + num[i + 1:]


def neighbour_swap(num):  # 1234 -> 1324
    for i in range(len(num) - 1):
        if num[i] != num[i + 1]:
            yield num[:i] + num[i + 1] + num[i] + num[i + 2:]


def jump_swap(num):  # 1234 -> 3214 (digits one apart swapped)
    for i in range(len(num) - 2):
        if num[i] != num[i + 2]:
            yield num[:i] + num[i + 2] + num[i + 1] + num[i] + num[i + 3:]


def twin_error(num):  # 1155 -> 2255 (a doubled digit typed as another doubled digit)
    for i in range(len(num) - 1):
        if num[i] == num[i + 1]:
            for d in "0123456789":
                if d != num[i]:
                    yield num[:i] + d + d + num[i + 2:]


MISTAKES = {
    "Wrong digit": wrong_digit,
    "Neighbour swap": neighbour_swap,
    "Jump swap": jump_swap,
    "Twin error": twin_error,
}


# ---------- 3. Report ----------

def run_mistakes(algo, number, mistake):
    """Returns (caught, missed_list) for every mistyped version of a valid number."""
    caught, missed = 0, []
    for wrong in mistake(number):
        if is_valid(algo, wrong):
            missed.append(wrong)
        else:
            caught += 1
    return caught, missed


def diff(a, b):
    return ", ".join(f"pos {i + 1}: {a[i]}->{b[i]}" for i in range(len(a)) if a[i] != b[i])


def full_report(samples=2000, seed=42):
    rng = random.Random(seed)  # fixed seed so the demo gives the same numbers every time
    print(f"Testing {samples} random valid numbers per algorithm against every possible typing mistake.\n")
    print(f"{'Algorithm':22}" + "".join(f"{n:>16}" for n in MISTAKES))
    print("-" * (22 + 16 * len(MISTAKES)))
    examples = {}
    for aname, (algo, length) in ALGORITHMS.items():
        row = f"{aname:22}"
        for mname, mistake in MISTAKES.items():
            caught = total = 0
            for _ in range(samples):
                num = make_valid(algo, length, rng)
                c, missed = run_mistakes(algo, num, mistake)
                caught += c
                total += c + len(missed)
                if missed:
                    examples.setdefault((aname, mname), (num, missed[0]))
            row += f"{100 * caught / total:>15.2f}%"
        print(row)
    print("\n(% of mistakes CAUGHT - 100% means that kind of mistake can never slip through)\n")
    print("Examples of mistakes that SLIPPED THROUGH (the wrong number still looks valid):")
    for (aname, mname), (good, bad) in examples.items():
        print(f"  {aname:20} {mname:15} {good}  ->  {bad}   [{diff(good, bad)}]")


def check_one(number):
    number = number.replace(" ", "").replace("-", "").upper()
    if len(number) < 2 or not number[:-1].isdigit() or not (number[-1].isdigit() or number[-1] == "X"):
        print("Please type digits only (an ISBN may end in X).")
        return
    print(f"Number: {number}\n")
    for aname, (algo, _) in ALGORITHMS.items():
        if not is_valid(algo, number):
            print(f"{aname:20} INVALID (check digit should be {algo(number[:-1])})")
            continue
        print(f"{aname:20} VALID")
        for mname, mistake in MISTAKES.items():
            caught, missed = run_mistakes(algo, number, mistake)
            if caught + len(missed):
                slipped = f"   slipped through: {', '.join(missed[:3])}" if missed else ""
                print(f"    {mname:15} caught {caught}/{caught + len(missed)}{slipped}")


# ---------- 4. Self-tests (known real-world valid numbers) ----------

def self_test():
    assert is_valid(luhn, "79927398713")        # standard Luhn example
    assert is_valid(luhn, "4111111111111111")   # Visa's published test card number
    assert not is_valid(luhn, "79927398710")
    assert is_valid(ean13, "4006381333931")     # real EAN-13 barcode
    assert is_valid(ean13, "9780306406157")     # ISBN-13 is an EAN-13
    assert is_valid(isbn10, "0306406152")
    assert is_valid(isbn10, "080442957X")       # check value 10 is written as X
    assert is_valid(verhoeff, "2363")           # textbook Verhoeff example
    assert not is_valid(verhoeff, "2364")
    assert is_valid(luhn, "091") and is_valid(luhn, "901")  # Luhn's blind spot: 09 <-> 90
    assert is_valid(ean13, "1600000000001") and is_valid(ean13, "6100000000001")  # EAN misses 1 <-> 6
    for algo, length in ALGORITHMS.values():    # every algorithm catches every single wrong digit
        num = make_valid(algo, length, random.Random(1))
        assert run_mistakes(algo, num, wrong_digit)[1] == []
    print("All self-tests passed.")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "test":
        self_test()
    elif arg:
        check_one(arg)
    else:
        full_report()
