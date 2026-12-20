# Genesis 2.0 – Week 1

## Project
CSV-based trading simulation using Python.

## Author
Name: Lokesh

## Validator
Name: Sai

## Language
Python 3

## Data source
The data was given in genesis_2.0_guide 1 pdf

## Execution command
```powershell
python test_code.py > actual.txt
```

## Output comparison
```powershell
Compare-Object (Get-Content actual.txt) (Get-Content expected.txt)
```

## Description
The program reads daily stock opening and closing prices from a CSV file and simulates buying and selling shares.

It calculates:
- Transaction fees
- Remaining cash
- Number of shares
- Daily equity
- Simple returns
- Logarithmic returns