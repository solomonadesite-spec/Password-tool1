from zxcvbn import zxcvbn

def analyze_password(password):
    result = zxcvbn(password)
    score = result['score']
    crack_time = result['crack_times_display']['offline_slow_hashing_1e4_per_second']
    feedback = result['feedback']['suggestions']
    warning = result['feedback'].get('warning', '')
    guesses = result['guesses']

    labels = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"]
    bars = ["[#    ]", "[##   ]", "[###  ]", "[#### ]", "[#####]"]

    print(f"\n{'='*50}")
    print(f"  Password  : {password}")
    print(f"  Strength  : {labels[score]}  {bars[score]}  ({score}/4)")
    print(f"  Crack Time: {crack_time}")
    print(f"  Guesses   : {guesses:,}")
    if warning:
        print(f"  Warning   : {warning}")
    if feedback:
        print(f"  Tips:")
        for tip in feedback:
            print(f"    - {tip}")
    else:
        print(f"  Tips      : Looks good!")
    print(f"{'='*50}")

if __name__ == "__main__":
    test_passwords = [
        "password", "password123", "P@ssw0rd",
        "hello", "T!g3r$_2024#Nx",
        "correcthorsebatterystaple", "Vy#9kL$mN2@qRt7!",
    ]
    print("\n PASSWORD STRENGTH ANALYZER")
    for pwd in test_passwords:
        analyze_password(pwd)