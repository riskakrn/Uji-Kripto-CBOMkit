import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, ec, padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

rsa_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
rsa_key.sign(b"data uji", padding.PKCS1v15(), hashes.SHA256())

ec_key = ec.generate_private_key(ec.SECP256R1())
ec_key.sign(b"data uji", ec.ECDSA(hashes.SHA256()))

aes = AESGCM(AESGCM.generate_key(bit_length=128))
aes.encrypt(os.urandom(12), b"data uji", None)
