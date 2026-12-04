# Check Digit Lab

Barcodes, bank cards and ID numbers end in a check digit calculated from the other digits. This lab calculates and verifies that digit, simulates typing mistakes on valid numbers, and reports which mistakes are caught and which slip through.

Rules covered: **Luhn** (bank cards), **EAN-13** (barcodes), **ISBN-10** (books), **Verhoeff** (Aadhaar).
Mistakes simulated: wrong digit, neighbour swap, jump swap, twin error.

## Run the web demo
Open `index.html` in any browser, or use VS Code's Live Server ("Go Live"). No install needed.

## Run the Python program
```bash
python3 lab.py                 # full report: every rule vs every mistake
python3 lab.py 79927398713     # check one number and test every typo on it
python3 lab.py test            # self-tests with known valid numbers
```

## Results (% of mistakes caught)

| Rule | Wrong digit | Neighbour swap | Jump swap | Twin |
|---|---|---|---|---|
| Luhn | 100% | 97.7% | 0% | 93.5% |
| EAN-13 | 100% | 88.3% | 0% | 88.9% |
| ISBN-10 | 100% | 100% | 100% | 88.4% |
| Verhoeff | 100% | 100% | 94.3% | 95.6% |

- Every rule catches a single wrong digit.
- Luhn misses the swap 09 ↔ 90; EAN-13 misses neighbour swaps of digits 5 apart (1 ↔ 6).
- Both miss every jump swap, because positions two apart get the same weight.
- Verhoeff catches every neighbour swap, which is one reason Aadhaar uses it.

All numbers used are randomly generated or published test values, not real cards or IDs.
