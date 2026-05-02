import hashlib

def hash_password(password, algorithm='md5'):
    if algorithm == 'md5':
        return hashlib.md5(password.encode()).hexdigest()
    elif algorithm == 'sha256':
        return hashlib.sha256(password.encode()).hexdigest()
    elif algorithm == 'sha1':
        return hashlib.sha1(password.encode()).hexdigest()

if __name__ == "__main__":
    passwords = ["hello123", "password", "T!g3r$_2024#Nx", "abc"]
    print("=" * 60)
    print("         🔐 PASSWORD HASHING DEMO")
    print("=" * 60)
    for p in passwords:
        print(f"\nPassword : {p}")
        print(f"MD5      : {hash_password(p, 'md5')}")
        print(f"SHA-1    : {hash_password(p, 'sha1')}")
        print(f"SHA-256  : {hash_password(p, 'sha256')}")