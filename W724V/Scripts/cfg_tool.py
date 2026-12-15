import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

src = Path(sys.argv[1])
ct = bytes.fromhex(src.read_text().strip())[32:-4]
d = Cipher(algorithms.AES(bytes(32)), modes.CBC(b"\x83" * 16)).decryptor()
pt = d.update(ct) + d.finalize()
src.with_name(src.stem + "_decrypted.xml").write_bytes(pt[:-pt[-1]]) 