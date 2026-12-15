# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun bounty](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/zhangzy3g-code/crack-128-big-numbers-fastest-python/rank.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/zhangzy3g-code/crack-128-big-numbers-fastest-python/reward.svg)](https://make.fun/bounty/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Fast prime factorization of up to 128 64-bit integers in pure Python, built for make.fun's "Crack 128 Big Numbers: Fastest Python Factorer" bounty ($2 in USDC).

## Algorithm

1. **Primorial-gcd small-factor stripping** — the product of all primes below 1000 (the primorial) is precomputed once. A single `gcd(n, PRIMORIAL)` reveals every small prime factor of `n` at once, which are then divided out with multiplicity. This replaces hundreds of trial divisions with one big-integer gcd.
2. **Deterministic Miller-Rabin, tiered by size** — primality is decided with proven deterministic base sets chosen by magnitude: bases `(2, 3, 5, 7)` below 3,215,031,751; `(2, 3, 5, 7, 11, 13, 17)` below 341,550,071,728,321; and the known 7-base set `(2, 325, 9375, 28178, 450775, 9780504, 1795265022)` for the full range below 2^64. Smaller inputs therefore run fewer modular exponentiations, with no probabilistic error anywhere in range.
3. **Pollard-Brent rho** — remaining composites are split with Brent's cycle-finding variant of Pollard's rho, batching differences into a running product and taking a gcd only every 64 steps. Perfect squares are detected up front via `isqrt`. Recursion continues until every factor is prime; results are sorted ascending. Repeated input values are memoized.

## Usage

The program follows the bounty harness convention:

- If `/input/` contains a file `<id>.in`, it reads that file and writes the answer to `/output/<id>.out`.
- Otherwise it reads from stdin and writes to stdout.

Input format: the first integer is the count `k` (up to 128), followed by `k` integers to factor. Output: one line per input number, its prime factors in ascending order separated by single spaces (an empty line for values below 2).

```sh
python3 main.py < input.in > output.out
```

## License

MIT — see [LICENSE](LICENSE).
