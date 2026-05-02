import hashlib
import itertools
import string
import time
import os

def hash_password(password, algorithm='md5'):
    if algorithm == 'md5':
        return hashlib.md5(password.encode()).hexdigest()
    elif algorithm == 'sha256':
        return hashlib.sha256(password.encode()).hexdigest()

def dictionary_attack(target_hash, wordlist_path, algorithm='md5'):
    print(f"\n[*] Starting Dictionary Attack...")
    print(f"    Hash     : {target_hash}")
    print(f"    Wordlist : {wordlist_path}\n")
    start = time.time()
    attempts = 0

    with open(wordlist_path, 'r', errors='ignore') as f:
        words = f.readlines()

    print(f"    Loaded {len(words):,} words...\n")

    for word in words:
        word = word.strip()
        attempts += 1
        if hash_password(word, algorithm) == target_hash:
            elapsed = time.time() - start
            print(f"\n    [+] Password CRACKED : {word}")
            print(f"    [+] Time             : {elapsed:.4f}s")
            print(f"    [+] Attempts         : {attempts:,}")
            return word

    print(f"\n    [-] Not found. Attempts: {attempts:,}")
    return None

def brute_force(target_hash, max_length=4, algorithm='md5'):
    print(f"\n[*] Starting Brute Force Attack...")
    print(f"    Hash      : {target_hash}")
    print(f"    Max Length: {max_length}\n")
    chars = string.ascii_lowercase + string.digits
    start = time.time()
    attempts = 0

    for length in range(1, max_length + 1):
        total = len(chars) ** length
        print(f"    Trying length {length} ({total:,} combos)...")
        for combo in itertools.product(chars, repeat=length):
            guess = ''.join(combo)
            attempts += 1
            if hash_password(guess, algorithm) == target_hash:
                elapsed = time.time() - start
                print(f"\n    [+] Password CRACKED : {guess}")
                print(f"    [+] Time             : {elapsed:.4f}s")
                print(f"    [+] Attempts         : {attempts:,}")
                return guess

    print(f"\n    [-] Not found within length {max_length}.")
    return None

if __name__ == "__main__":
    # ── Change this to "wordlists\\rockyou.txt" once downloaded ──
    wordlist_path = "wordlists\\rockyou.txt"

    if not os.path.exists(wordlist_path):
        print("[!] rockyou.txt not found. Creating demo wordlist...")
        os.makedirs("wordlists", exist_ok=True)
        demo = ["123456","password","hello123","qwerty","abc123",
                "monkey","letmein","dragon","master","sunshine"]
        with open(wordlist_path, 'w') as f:
            f.write('\n'.join(demo))
        print("[+] Demo wordlist created.\n")

    print("=" * 55)
    print("      PASSWORD CRACKER - ETHICAL SIMULATION")
    print("=" * 55)

    # Test 1 - Dictionary
    print("\n[TEST 1] Dictionary Attack on 'hello123'")
    target = hash_password("hello123")
    dictionary_attack(target, wordlist_path)

    # Test 2 - Brute Force
    print("\n[TEST 2] Brute Force Attack on 'ab3'")
    target2 = hash_password("ab3")
    brute_force(target2, max_length=4)

    print("\n" + "="*55)
    print("  For educational purposes only.")
    print("="*55)