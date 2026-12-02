# Brute-Force Hash Cracker (Python)

A learning project that shows why short passwords stored as fast, unsalted hashes are weak. It tries every lowercase-letter and digit combination up to a set length and compares each one's MD5, SHA-1, or SHA-256 hash to the target. Standard library only.

**Authorized use only.** Crack hashes you generated yourself or that you have permission to test.

## Usage

```bash
python -c "import hashlib; print(hashlib.md5(b'9999').hexdigest())"   # make a test hash
python HashCrack.py fa246d0262c3925617b0c72bb20eeb1d -a md5 -l 4
```

## What it shows

- On my laptop, in pure Python, it tried every 1 to 4 character password (about 1.7 million candidates) in under 2 seconds, roughly 1 million guesses per second.
- Each extra character multiplies the work by 36. At this speed, 8 characters (2.8 trillion candidates) would take about a month. GPU tools such as Hashcat are many times faster, so length alone is not enough.
- MD5 and SHA-256 took the same time here. Both are designed to be fast, which is the problem: password storage needs a slow, salted algorithm such as bcrypt, scrypt, or Argon2.

## Limits and what I would add next

- Pure brute force, no wordlist or rules. A dictionary attack would find real-world passwords much faster.
- No salt handling, so it cannot crack salted hashes.
- Single-threaded.
