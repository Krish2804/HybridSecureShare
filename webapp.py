# webapp.py

from flask import Flask, render_template_string, request, send_file, redirect, url_for, flash
import os
import json
import base64
from werkzeug.utils import secure_filename
from crypto.kyber_utils import generate_kyber_keypair
from crypto.dilithium_utils import generate_dilithium_keypair, sign_data, verify_signature
from crypto.hybrid_encrypt import hybrid_encrypt, hybrid_decrypt

app = Flask(__name__)
app.secret_key = 'supersecret'
UPLOAD_FOLDER = "uploads"
ENCRYPTED_FOLDER = "encrypted"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(ENCRYPTED_FOLDER, exist_ok=True)

# HTML template (inline)
TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>HybridSecureShare GUI</title></head>
<body>
    <h2>🔐 HybridSecureShare - Quantum-Safe Web GUI</h2>

    <h3>Encrypt & Sign File</h3>
    <form action="/encrypt" method="post" enctype="multipart/form-data">
        <input type="file" name="file" required>
        <input type="submit" value="Encrypt + Sign">
    </form>

    <h3>Verify & Decrypt File</h3>
    <form action="/decrypt" method="post" enctype="multipart/form-data">
        <label>Encrypted JSON File:</label><br>
        <input type="file" name="json_file" required><br><br>
        <label>Signature (.sig) File:</label><br>
        <input type="file" name="sig_file" required><br><br>
        <input type="submit" value="Verify + Decrypt">
    </form>

    {% with messages = get_flashed_messages() %}
      {% if messages %}
        <ul>{% for msg in messages %}
          <li style="color:green;">{{ msg }}</li>
        {% endfor %}</ul>
      {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(TEMPLATE)

@app.route('/encrypt', methods=['POST'])
def encrypt_route():
    file = request.files['file']
    if not file:
        return redirect(url_for('index'))

    filename = secure_filename(file.filename)
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)

    generate_kyber_keypair()
    generate_dilithium_keypair()

    with open(input_path, 'rb') as f:
        data = f.read()

    encrypted_data = hybrid_encrypt(data)
    encrypted_data['ciphertext_kem'] = base64.b64encode(bytes.fromhex(encrypted_data['ciphertext_kem'])).decode()

    json_path = os.path.join(ENCRYPTED_FOLDER, filename + ".json")
    sig_path = os.path.join(ENCRYPTED_FOLDER, filename + ".sig")

    with open(json_path, 'w') as f:
        json.dump(encrypted_data, f, indent=4)

    with open(json_path, 'rb') as f:
        signature = sign_data(f.read())

    with open(sig_path, 'wb') as f:
        f.write(signature)

    flash(f"✅ File encrypted and signed. Download below:")
    return f"""
        <p><a href="/download/{os.path.basename(json_path)}">Download Encrypted File (.json)</a></p>
        <p><a href="/download/{os.path.basename(sig_path)}">Download Signature File (.sig)</a></p>
        <p><a href="/">Back</a></p>
    """

@app.route('/decrypt', methods=['POST'])
def decrypt_route():
    json_file = request.files['json_file']
    sig_file = request.files['sig_file']

    json_path = os.path.join(UPLOAD_FOLDER, secure_filename(json_file.filename))
    sig_path = os.path.join(UPLOAD_FOLDER, secure_filename(sig_file.filename))

    json_file.save(json_path)
    sig_file.save(sig_path)

    with open(json_path, 'rb') as f:
        encrypted_bytes = f.read()

    with open(sig_path, 'rb') as f:
        signature = f.read()

    if not verify_signature(encrypted_bytes, signature):
        return "❌ Signature verification failed. Aborting."

    encrypted_data = json.loads(encrypted_bytes.decode())
    encrypted_data['ciphertext_kem'] = base64.b64decode(encrypted_data['ciphertext_kem']).hex()

    try:
        plaintext = hybrid_decrypt(encrypted_data)
    except Exception as e:
        return f"❌ Decryption failed: {str(e)}"

    output_file = os.path.join(ENCRYPTED_FOLDER, "decrypted_file")
    with open(output_file, 'wb') as f:
        f.write(plaintext)

    flash("✅ File verified and decrypted successfully.")
    return f"""
        <p><a href="/download/{os.path.basename(output_file)}">Download Decrypted File</a></p>
        <p><a href="/">Back</a></p>
    """

@app.route('/download/<filename>')
def download(filename):
    path = os.path.join(ENCRYPTED_FOLDER, filename)
    return send_file(path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
