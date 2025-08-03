# cli.py

import argparse
import os
from crypto.kyber_utils import generate_kyber_keypair
from crypto.dilithium_utils import generate_dilithium_keypair, sign_data, verify_signature
from file_handler.file_encryptor import encrypt_file
from file_handler.file_decryptor import decrypt_file

def main():
    parser = argparse.ArgumentParser(description="HybridSecureShare CLI - Kyber + AES + Dilithium")

    subparsers = parser.add_subparsers(dest='command', help='Commands')

    # Encrypt command
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('--input', required=True, help='Path to input file to encrypt')
    encrypt_parser.add_argument('--output', required=True, help='Path to save encrypted JSON file')
    encrypt_parser.add_argument('--sign', action='store_true', help='Digitally sign the encrypted file (Dilithium)')

    # Decrypt command
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('--input', required=True, help='Path to encrypted JSON file')
    decrypt_parser.add_argument('--output', required=True, help='Path to save decrypted file')
    decrypt_parser.add_argument('--verify', action='store_true', help='Verify digital signature before decrypting')

    args = parser.parse_args()

    # Ensure keys exist
    if not os.path.exists("keys/kyber_public.key") or not os.path.exists("keys/kyber_private.key"):
        print("[*] Generating Kyber keypair...")
        generate_kyber_keypair()
    else:
        print("[✓] Kyber keypair already exists.")

    if args.command == 'encrypt' and getattr(args, 'sign', False):
        if not os.path.exists("keys/dilithium_public.key") or not os.path.exists("keys/dilithium_private.key"):
            print("[*] Generating Dilithium keypair...")
            generate_dilithium_keypair()
        else:
            print("[✓] Dilithium keypair already exists.")

    elif args.command == 'decrypt' and getattr(args, 'verify', False):
        if not os.path.exists("keys/dilithium_public.key") or not os.path.exists("keys/dilithium_private.key"):
            print("[*] Generating Dilithium keypair...")
            generate_dilithium_keypair()
        else:
            print("[✓] Dilithium keypair already exists.")

    if args.command == 'encrypt':
        print(f"[*] Encrypting {args.input} → {args.output}")
        encrypt_file(args.input, args.output)

        if args.sign:
            print("[*] Signing encrypted file...")
            with open(args.output, 'rb') as f:
                data = f.read()
            signature = sign_data(data)

            sig_path = args.output + ".sig"
            with open(sig_path, 'wb') as f:
                f.write(signature)
            print(f"[✔] Signature saved to: {sig_path}")

    elif args.command == 'decrypt':
        if args.verify:
            print("[*] Verifying digital signature...")
            sig_path = args.input + ".sig"
            if not os.path.exists(sig_path):
                print(f"[✘] Signature file not found: {sig_path}")
                return

            with open(args.input, 'rb') as f:
                data = f.read()
            with open(sig_path, 'rb') as f:
                signature = f.read()

            if not verify_signature(data, signature):
                print("[✘] Signature verification failed! Aborting decryption.")
                return

            print("[✔] Signature verified successfully.")

        print(f"[*] Decrypting {args.input} → {args.output}")
        decrypt_file(args.input, args.output)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
