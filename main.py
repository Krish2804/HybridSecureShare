# main.py

from crypto.kyber_utils import generate_kyber_keypair
from file_handler.file_encryptor import encrypt_file
from file_handler.file_decryptor import decrypt_file
import os

def main():
    print("🔐 HybridSecureShare: Post-Quantum + AES File Protection")

    # Step 1: Generate Kyber keypair if not already present
    if not (os.path.exists("keys/kyber_public.key") and os.path.exists("keys/kyber_private.key")):
        print("[*] Generating Kyber keypair...")
        generate_kyber_keypair()
    else:
        print("[✓] Kyber keypair already exists.")

    # Step 2: Encrypt the sample file
    input_file = "sample_files/sample.txt"
    encrypted_file = "sample_files/sample_encrypted.json"
    print(f"[*] Encrypting file: {input_file}")
    encrypt_file(input_file, encrypted_file)

    # Step 3: Decrypt the file
    decrypted_output = "sample_files/sample_decrypted.txt"
    print(f"[*] Decrypting file to: {decrypted_output}")
    decrypt_file(encrypted_file, decrypted_output)

    # Step 4: Verify the result
    print("\n[✓] Encryption & Decryption process completed.")
    print(f"    ➤ Original:   {input_file}")
    print(f"    ➤ Encrypted:  {encrypted_file}")
    print(f"    ➤ Decrypted:  {decrypted_output}")

if __name__ == "__main__":
    main()
