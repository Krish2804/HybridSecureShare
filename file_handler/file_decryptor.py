# file_handler/file_decryptor.py

import os
import json
import base64
from crypto.hybrid_encrypt import hybrid_decrypt

def decrypt_file(encrypted_file_path: str, output_file_path: str):
    """
    Reads encrypted JSON, decodes and decrypts it using hybrid scheme,
    and writes the decrypted binary data to output file.
    """
    if not os.path.exists(encrypted_file_path):
        raise FileNotFoundError(f"[✘] Encrypted file not found: {encrypted_file_path}")

    with open(encrypted_file_path, 'r') as f:
        encrypted_data = json.load(f)

    try:
        # Convert base64 back to hex string
        encrypted_data["ciphertext_kem"] = base64.b64decode(encrypted_data["ciphertext_kem"]).hex()
        plaintext = hybrid_decrypt(encrypted_data)
    except Exception as e:
        raise ValueError(f"[✘] Decryption failed: {str(e)}")

    with open(output_file_path, 'wb') as f:
        f.write(plaintext)

    print(f"[✔] File decrypted and saved to: {output_file_path}")
