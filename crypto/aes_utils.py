# crypto/aes_utils.py

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Protocol.KDF import HKDF
from Crypto.Hash import SHA256
import base64

def derive_aes_key(shared_secret: bytes, key_length=32) -> bytes:
    """
    Derives a strong AES key from a shared secret using HKDF.
    """
    return HKDF(shared_secret, key_length, salt=None, hashmod=SHA256)

def aes_encrypt(plaintext: bytes, aes_key: bytes) -> tuple:
    """
    Encrypts the plaintext using AES-GCM.
    Returns base64-encoded (ciphertext, nonce, tag).
    """
    cipher = AES.new(aes_key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)

    return (
        base64.b64encode(ciphertext).decode(),
        base64.b64encode(cipher.nonce).decode(),
        base64.b64encode(tag).decode()
    )


def aes_decrypt(ciphertext_b64: str, nonce_b64: str, tag_b64: str, aes_key: bytes) -> bytes:
    """
    Decrypts the AES-GCM encrypted data.
    Inputs must be base64-encoded strings.
    Returns plaintext bytes.
    """
    ciphertext = base64.b64decode(ciphertext_b64)
    nonce = base64.b64decode(nonce_b64)
    tag = base64.b64decode(tag_b64)

    cipher = AES.new(aes_key, AES.MODE_GCM, nonce=nonce)
    plaintext = cipher.decrypt_and_verify(ciphertext, tag)
    return plaintext
