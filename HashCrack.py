"""Brute-force hash cracker (learning project).

Shows why short passwords stored as fast, unsalted hashes fail.
Use only on hashes you created yourself or are authorized to test.
"""
import argparse
import hashlib
import itertools
import string

ALGORITHMS = ("md5", "sha1", "sha256")
CHARSET = string.ascii_lowercase + string.digits


def crack_hash(hash_to_crack, algorithm="md5", max_length=4, charset=CHARSET):
    """Try every charset combination up to max_length. Return the match or None."""
    if algorithm not in ALGORITHMS:
        raise ValueError(f"algorithm must be one of {ALGORITHMS}")
    target = hash_to_crack.strip().lower()
    for length in range(1, max_length + 1):
        for candidate in itertools.product(charset, repeat=length):
            password = "".join(candidate)
            if hashlib.new(algorithm, password.encode()).hexdigest() == target:
                return password
    return None


def main():
    p = argparse.ArgumentParser(description="Brute-force a hash you are authorized to test.")
    p.add_argument("hash", help="hex digest to crack")
    p.add_argument("-a", "--algorithm", choices=ALGORITHMS, default="md5")
    p.add_argument("-l", "--max-length", type=int, default=4, help="longest password to try (default 4)")
    a = p.parse_args()
    password = crack_hash(a.hash, a.algorithm, a.max_length)
    print(f"[+] Password found: {password}" if password else "[-] Password not found.")


if __name__ == "__main__":
    main()
