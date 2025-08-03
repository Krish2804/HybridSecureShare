# crypto/dilithium_utils.py

import oqs
import os

DILITHIUM_KEYS_DIR = "keys"
DILITHIUM_PUBLIC_KEY_PATH = os.path.join(DILITHIUM_KEYS_DIR, "dilithium_public.key")
DILITHIUM_PRIVATE_KEY_PATH = os.path.join(DILITHIUM_KEYS_DIR, "dilithium_private.key")


def generate_dilithium_keypair():
    """Generates Dilithium keypair and saves to disk."""
    if not os.path.exists(DILITHIUM_KEYS_DIR):
        os.makedirs(DILITHIUM_KEYS_DIR)

    with oqs.Signature("Dilithium3") as sig:
        public_key = sig.generate_keypair()
        secret_key = sig.export_secret_key()

        with open(DILITHIUM_PUBLIC_KEY_PATH, "wb") as f:
            f.write(public_key)
        with open(DILITHIUM_PRIVATE_KEY_PATH, "wb") as f:
            f.write(secret_key)

    print("[✔] Dilithium keypair generated and saved.")


def sign_data(data: bytes) -> bytes:
    """Signs data using Dilithium3 and stores keypair for verification."""
    with oqs.Signature("Dilithium3") as sig:
        public_key = sig.generate_keypair()
        secret_key = sig.export_secret_key()

        with open(DILITHIUM_PUBLIC_KEY_PATH, 'wb') as f:
            f.write(public_key)
        with open(DILITHIUM_PRIVATE_KEY_PATH, 'wb') as f:
            f.write(secret_key)

        return sig.sign(data)


def verify_signature(data: bytes, signature: bytes) -> bool:
    """Verifies a Dilithium signature using the given public key directly."""
    with open(DILITHIUM_PUBLIC_KEY_PATH, 'rb') as f:
        public_key = f.read()

    with oqs.Signature("Dilithium3") as sig:
        return sig.verify(data, signature, public_key)
