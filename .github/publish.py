"""Publish public assets first and replace each page only after a complete upload."""
import os
from pathlib import Path
import subprocess
from urllib.parse import quote

password = os.environ.pop("REG_FTPS_PASSWORD")
if not password or any(ch in password for ch in "\r\n"):
    raise ValueError("Check REG_FTPS_PASSWORD")
escaped = password.replace("\\", "\\\\").replace('"', '\\"')
auth = f'user = "u3731904_dvdeploy:{escaped}"\n'.encode()
files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
assets = [f for f in files if f.startswith(("css/", "js/", "img/", "video/"))
          and Path(f).suffix.lower() in {".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".avif", ".woff2"}]
pages = [f for f in files if f.endswith("/index.html")]
paths = ["favicon.ico", "site.webmanifest", "yandex_cb538c9c760125d9.html", "google702c5053c84d0005.html", "callback.php"] + assets + pages + ["index.html", "sitemap.xml", "robots.txt"]
for name in paths:
    if Path(name).is_symlink() or not Path(name).stat().st_size or not all(
            c.isalnum() or c in "/._-" for c in name):
        raise ValueError(name)

curl = ["curl", "-q", "--silent", "--show-error", "--fail", "--connect-timeout", "15", "--max-time", "90"]
for name in paths:
    print("Uploading", name, flush=True)
    temp = Path(name).name + ".upload"
    subprocess.run(curl + ["--config", "-", "--ssl-reqd", "--ftp-create-dirs",
        "--upload-file", name, "--quote", "-RNFR " + temp, "--quote", "-RNTO " + Path(name).name,
        "ftp://server169.hosting.reg.ru/" + quote(str(Path(name).with_name(temp)))],
        input=auth, check=True)

for name in paths:
    url = "https://fdvcontainer.ru/" + quote(name) + "?check=" + os.environ["GITHUB_SHA"]
    expected = b'{"service":"fdv-callback"}' if name == "callback.php" else Path(name).read_bytes()
    if subprocess.check_output(curl + [url]) != expected:
        raise RuntimeError("HTTPS content mismatch: " + name)
print("Verified", len(paths), "files over HTTPS")
