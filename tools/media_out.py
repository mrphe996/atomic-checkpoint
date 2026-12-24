"""Lock repaired films and printed notes and put them on the throw-away branch `mv-transit-enc`; supabase/functions/media-in fetches and unlocks them.
  python3 tools/media_out.py <public key.json> media/mv/sc7/9-4-3.mp4 media/books/s7u11.pdf …    (paths under web/)  → prints the entry file for media-in"""
import base64, hashlib, json, os, subprocess, sys, tempfile
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); num = lambda s: int.from_bytes(base64.urlsafe_b64decode(s + "=" * (-len(s) % 4)), "big")
k = json.load(open(sys.argv[1])); pub = rsa.RSAPublicNumbers(num(k["e"]), num(k["n"])).public_key(); d = tempfile.mkdtemp(prefix="media_out"); lst = {}
for f in sys.argv[2:]:
    name = "lesson-videos/" + f[9:] if f.startswith("media/mv/") else "lesson-docs/" + f[6:]; x = open(os.path.join(ROOT, "web", f), "rb").read(); key, iv = os.urandom(32), os.urandom(12)
    open(os.path.join(d, name.replace("/", "_") + ".enc"), "wb").write(pub.encrypt(key, padding.OAEP(padding.MGF1(hashes.SHA256()), hashes.SHA256(), None)) + iv + AESGCM(key).encrypt(iv, x, None)); lst[name] = hashlib.sha256(x).hexdigest()
git = lambda *a, **e: subprocess.run(["git", "-C", d, *a], check=True, capture_output=True, text=True, env={**os.environ, **e}).stdout.strip()
url = subprocess.run(["git", "-C", ROOT, "remote", "get-url", "origin"], capture_output=True, text=True, check=True).stdout.strip()
git("init", "-q"); git("add", "."); git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m", "locked media for media-in"); git("push", "-q", "-f", url, "HEAD:refs/heads/mv-transit-enc"); sha = git("rev-parse", "HEAD")
print(f"serve('{sha}', {json.dumps(lst)});")
