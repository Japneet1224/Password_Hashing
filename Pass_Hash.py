import hashlib
import os

def demonstrate_hashing():
    print("\n=== SHA-256 Hash Generator ===")
    password = input("Enter a password to see its hash: ").strip()

    if not password:
        print("[-] You must enter a password.")
        return

    # 1. Basic SHA-256 Hashing (No Salt)
    # encode('utf-8') converts the string into bytes, which the hashing algorithm requires.
    basic_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
    
    print("\n--- 1. Basic Hashing ---")
    print(f"Input Data: '{password}'")
    print(f"SHA-256 Hash: {basic_hash}")
    print(f"Length: {len(basic_hash)} characters")

    # 2. Salted SHA-256 Hashing
    # Generating a random 16-byte salt to add to the password
    salt = os.urandom(16)
    
    # pbkdf2_hmac applies the hash 100,000 times to make it harder to crack
    salted_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000).hex()

    print("\n--- 2. Advanced: Salted Hashing ---")
    print("[i] What is a Salt? A random string added to the password before hashing to prevent patterns.")
    print(f"Generated Salt (Hex): {salt.hex()}")
    print(f"Salted SHA-256 Hash:  {salted_hash}")

# --- Interactive Execution ---
if __name__ == "__main__":
    print("Welcome to the Password Security Demonstrator.")
    
    while True:
        demonstrate_hashing()
        
        # Ask the user if they want to try another password
        cont = input("\nDo you want to hash another password? (y/n): ").strip().lower()
        if cont != 'y':
            print("Exiting tool. Goodbye!")
            break