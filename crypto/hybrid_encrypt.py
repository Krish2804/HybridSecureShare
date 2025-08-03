# crypto/hybrid_encrypt.py

from crypto.kyber_utils import (
    load_kyber_keypair,
    encapsulate_shared_secret,
    decapsulate_shared_secret
)
from crypto.aes_utils import (
    derive_aes_key,
    aes_encrypt,
    aes_decrypt
)

def hybrid_encrypt(plaintext: bytes) -> dict:
    """
    Performs hybrid encryption:
    1. Loads Kyber public key
    2. Generates shared secret and ciphertext using Kyber
    3. Derives AES key from shared secret
    4. Encrypts plaintext with AES-GCM
    Returns a dictionary containing everything needed to decrypt.
    """
    public_key, _ = load_kyber_keypair()
    ciphertext_kem, shared_secret = encapsulate_shared_secret(public_key)
    aes_key = derive_aes_key(shared_secret)

    ciphertext_aes, nonce, tag = aes_encrypt(plaintext, aes_key)

    return {
        'ciphertext_kem': ciphertext_kem.hex(),
        'ciphertext_aes': ciphertext_aes,
        'nonce': nonce,
        'tag': tag
    }


def hybrid_decrypt(encrypted_data: dict) -> bytes:
    """
    Performs hybrid decryption:
    1. Loads Kyber private key
    2. Decapsulates shared secret using Kyber
    3. Derives AES key from shared secret
    4. Decrypts AES-GCM ciphertext
    """
    _, private_key = load_kyber_keypair()
    ciphertext_kem = bytes.fromhex(encrypted_data['ciphertext_kem'])

    shared_secret = decapsulate_shared_secret(ciphertext_kem, private_key)
    aes_key = derive_aes_key(shared_secret)

    return aes_decrypt(
        encrypted_data['ciphertext_aes'],
        encrypted_data['nonce'],
        encrypted_data['tag'],
        aes_key
    )
