# 🔐 HybridSecureShare

HybridSecureShare is a file encryption tool that combines **Post-Quantum Cryptography (Kyber)** and **Symmetric Encryption (AES-GCM)** to ensure future-proof and efficient data protection.

## 🚀 Features

- 🔐 **Kyber (Post-Quantum KEM)** for secure key exchange
- 🔒 **AES-GCM (256-bit)** for authenticated encryption
- 🧱 Clean modular architecture
- 📄 Encrypts/decrypts text files using a hybrid cryptographic scheme

## 📁 Project Structure

HybridSecureShare/
├── crypto/
│ ├── kyber_utils.py # Kyber key generation and shared secret functions
│ ├── aes_utils.py # AES encryption/decryption using the shared secret
│ └── hybrid_encrypt.py # Combines Kyber + AES logic
├── file_handler/
│ ├── file_encryptor.py # Encrypts a file using hybrid scheme
│ └── file_decryptor.py # Decrypts the hybrid encrypted file
├── keys/
│ ├── kyber_public.key # Kyber public key (generated)
│ └── kyber_private.key # Kyber private key (generated)
├── sample_files/
│ ├── sample.txt # File to be encrypted
│ ├── sample_encrypted.json # Encrypted output (JSON)
│ └── sample_decrypted.txt # Decrypted result
├── main.py # Runs full encryption + decryption cycle
├── requirements.txt
└── README.md


## 🛠️ Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/yourname/HybridSecureShare.git
    cd HybridSecureShare
    ```

2. Create a virtual environment (optional but recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # or venv\Scripts\activate on Windows
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## 📦 How to Use

1. Make sure `sample_files/sample.txt` exists with some content.
2. Run the main script:
    ```bash
    python main.py
    ```
3. Output files will be:
    - Encrypted: `sample_files/sample_encrypted.json`
    - Decrypted: `sample_files/sample_decrypted.txt`

## 🔐 Cryptographic Details

- **Kyber1024**: Key Encapsulation Mechanism (KEM) from NIST PQC Round 3
- **AES-GCM (256-bit)**: Symmetric authenticated encryption

## 🧠 Future Improvements

- Add digital signature with Dilithium
- Encrypt other file types (e.g., images, PDFs)
- Create CLI/GUI interface

## 👤 Author

Krishkumar Ashwinbhai Patel

## 📄 License

MIT License
