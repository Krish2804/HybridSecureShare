import oqs
import os

KEYS_DIR = "keys"
PUBLIC_KEY_PATH = os.path.join(KEYS_DIR, "kyber_public.key")
PRIVATE_KEY_PATH = os.path.join(KEYS_DIR, "kyber_private.key")


def generate_kyber_keypair():
    """Generates and saves Kyber keypair to disk."""
    if not os.path.exists(KEYS_DIR):
        os.makedirs(KEYS_DIR)

    with oqs.KeyEncapsulation("Kyber1024") as kem:
        public_key = kem.generate_keypair()
        secret_key = kem.export_secret_key()

        with open(PUBLIC_KEY_PATH, 'wb') as f:
            f.write(public_key)
        with open(PRIVATE_KEY_PATH, 'wb') as f:
            f.write(secret_key)

    print("[✔] Kyber keypair generated and saved.")


def load_kyber_keypair():
    """Loads public and private key from disk."""
    if not os.path.exists(PUBLIC_KEY_PATH) or not os.path.exists(PRIVATE_KEY_PATH):
        raise FileNotFoundError("Public or private key file missing.")

    with open(PUBLIC_KEY_PATH, 'rb') as f:
        public_key = f.read()
    with open(PRIVATE_KEY_PATH, 'rb') as f:
        secret_key = f.read()

    return public_key, secret_key


def encapsulate_shared_secret(public_key):
    """Encapsulates a shared secret using public key."""
    with oqs.KeyEncapsulation("Kyber1024") as kem:
        ciphertext, shared_secret = kem.encap_secret(public_key)
    return ciphertext, shared_secret


def decapsulate_shared_secret(ciphertext, secret_key):
    """Decapsulates shared secret using private key (new API)."""
    with oqs.KeyEncapsulation("Kyber1024", secret_key=secret_key) as kem:
        shared_secret = kem.decap_secret(ciphertext)
    return shared_secret
