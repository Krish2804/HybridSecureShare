# file_handler/file_encryptor.py

import os
import json
import base64
from crypto.hybrid_encrypt import hybrid_encrypt

def encrypt_file(input_file_path: str, output_file_path: str):
    """
    Reads a binary file, encrypts it using the hybrid encryption scheme,
    and writes the encrypted data to a JSON file.
    """
    if not os.path.exists(input_file_path):
        raise FileNotFoundError(f"[✘] Input file not found: {input_file_path}")

    with open(input_file_path, 'rb') as f:
        file_data = f.read()

    encrypted_data = hybrid_encrypt(file_data)

    # Base64 encode Kyber ciphertext to store in JSON
    encrypted_data["ciphertext_kem"] = base64.b64encode(bytes.fromhex(encrypted_data["ciphertext_kem"])).decode()

    with open(output_file_path, 'w') as f:
        json.dump(encrypted_data, f, indent=4)

    print(f"[✔] File encrypted and saved to: {output_file_path}")
