import os, sys
from math import gcd, isqrt

def _primes(limit=1000):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit:i] = b"\x00" * ((limit - 1 - i * i) // i + 1)
    return [i for i in range(limit) if sieve[i]]

SMALL = _primes()
SMALL_SET = frozenset(SMALL)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# deterministic Miller-Rabin base sets by size (proven bounds)
BASES_SMALL = (2, 3, 5, 7)                    # n < 3,215,031,751
BASES_MID = (2, 3, 5, 7, 11, 13, 17)          # n < 341,550,071,728,321
BASES_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)  # n < 2^64

def is_prime(n):
    if n < 1000:
        return n in SMALL_SET
    if n < 3215031751:
        bases = BASES_SMALL
    elif n < 341550071728321:
        bases = BASES_MID
    else:
        bases = BASES_BIG
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == nm1:
                break
        else:
            return False
    return True

def pollard(n):
    seed = (n * 2654435761) % n
    c0 = 1 + ((n >> 16) % 1000)
    for attempt in range(1000):
        y = (seed + attempt * 97) % n
        c = c0 + attempt
        m = 64
        g = 1
        r = 1
        q = 1
        x = 0
        ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = m if m < r - k else r - k
                for _ in range(lim):
                    y = (y * y + c) % n
                    q = (q * (x - y)) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
    return n

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    r = isqrt(n)
    if r * r == n:
        factor(r, out)
        factor(r, out)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)

def solve_one(n):
    if n < 2:
        return []
    out = []
    g = gcd(n, PRIMORIAL)
    if g > 1:
        for p in SMALL:
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                while g % p == 0:
                    g //= p
                if g == 1 or n == 1:
                    break
    if n > 1:
        rest = []
        factor(n, rest)
        out.extend(rest)
        out.sort()
    return out

def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
    else:
        data = sys.stdin.buffer.read()
        name = "stdin.in"
    nums = list(map(int, data.split()))
    if not nums:
        return
    values = nums[1:1 + nums[0]]
    cache = {}
    lines = []
    for v in values:
        line = cache.get(v)
        if line is None:
            line = " ".join(map(str, solve_one(v)))
            cache[v] = line
        lines.append(line)
    text = "\n".join(lines) + "\n"
    if names:
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", out_name), "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

if __name__ == "__main__":
    main()
