#!/usr/bin/env python3

import argparse


def cal_mean(numbers):
    return sum(numbers) / len(numbers)

parser = argparse.ArgumentParser(description="Calculate the mean of a list of numbers")
parser.add_argument("numbers", type=float, nargs="+", help="List of numbers")
parser.add_argument('-b', '--binary', action='store_true', help='Numbers are in binary (base 2)')
parser.add_argument('-o', '--octal', action='store_true', help='Numbers are in octal (base 8)')
parser.add_argument('-x', '--hex', action='store_true', help='Numbers are in hexadecimal (base 16)')

args = parser.parse_args()

if args.binary:
    base = 2
elif args.octal:
    base = 8
elif args.hex:
    base = 16
else:
    base = 10

if base == 10:
    numbers = [float(num) for num in args.numbers]
else:
    numbers = [int(num, base) for num in args.numbers]

mean = cal_mean(numbers)
print(f"The mean of the numbers is {mean}")