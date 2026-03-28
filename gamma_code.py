#!/usr/bin/env python3
"""gamma_code - Elias gamma coding for positive integers."""
import argparse, math

def gamma_encode(n: int) -> str:
    if n < 1: raise ValueError("Positive integers only")
    k = int(math.floor(math.log2(n)))
    return "0" * k + format(n, f"0{k+1}b")

def gamma_decode(bits: str) -> tuple:
    zeros = 0
    while zeros < len(bits) and bits[zeros] == "0":
        zeros += 1
    val = int(bits[zeros:zeros + zeros + 1], 2)
    return val, 2 * zeros + 1

def decode_sequence(bits: str) -> list:
    result, pos = [], 0
    while pos < len(bits):
        val, consumed = gamma_decode(bits[pos:])
        result.append(val)
        pos += consumed
    return result

def main():
    p = argparse.ArgumentParser(description="Elias gamma coding")
    p.add_argument("cmd", choices=["encode", "decode"])
    p.add_argument("values", nargs="+")
    args = p.parse_args()
    if args.cmd == "encode":
        total = 0
        for v in args.values:
            n = int(v)
            code = gamma_encode(n)
            print(f"{n} -> {code} ({len(code)} bits)")
            total += len(code)
        if len(args.values) > 1:
            print(f"Total: {total} bits")
    else:
        nums = decode_sequence(args.values[0])
        print(f"Decoded: {nums}")

if __name__ == "__main__":
    main()
