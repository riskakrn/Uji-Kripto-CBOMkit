import hashlib, os
from cryptography.hazmat.primitives.asymmetric import rsa, dsa
from Crypto.Cipher import DES  # PyCryptodome

hashlib.md5(b"x")
hashlib.sha1(b"x")
rsa.generate_private_key(public_exponent=65537, key_size=1024)
dsa.generate_private_key(key_size=2048)
nama = os.environ.get("ALGO", "sha256")
hashlib.new(nama, b"x")
DES.new(b"8bytekey", DES.MODE_ECB)
