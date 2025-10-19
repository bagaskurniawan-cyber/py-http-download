# Download a file via HTTP(S) with a basic progress indicator.
# Usage: python py_http_download.py https://example.com/file.zip out.zip
import sys, os, requests

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python py_http_download.py URL OUTPUT_PATH"); raise SystemExit(1)
    url, out = sys.argv[1], sys.argv[2]
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        total = int(r.headers.get("Content-Length", 0))
        done = 0
        with open(out, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk); done += len(chunk)
                    if total:
                        pct = done*100//total
                        print(f"\r{pct}% ({done}/{total} bytes)", end="")
    print("\nSaved ->", out)
