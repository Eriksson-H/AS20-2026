"""Look up one SHA-256 hash in VirusTotal without uploading a file."""

import argparse
import http.client
import json
import os
import re
import sys

ERRORS = {
    401: "Authentication failed. Check VT_API_KEY.",
    403: "Access denied. Check your API permissions.",
    404: "No report found for this hash. File safety is unknown.",
    429: "Rate limit or quota reached. Check your quota and try later.",
}


def lookup(digest, key):
    # A direct HTTPS request avoids forwarding the key on redirects.
    conn = http.client.HTTPSConnection("www.virustotal.com", timeout=15)
    try:
        conn.request("GET", f"/api/v3/files/{digest}", headers={"x-apikey": key})
        response = conn.getresponse()
        if response.status != 200:
            message = ERRORS.get(response.status, "Unexpected response from VirusTotal.")
            print(f"HTTP {response.status}: {message}", file=sys.stderr)
            return 1

        report = json.load(response)
        stats = report["data"]["attributes"]["last_analysis_stats"]
        if not isinstance(stats, dict) or not {"malicious", "suspicious"} <= stats.keys():
            raise ValueError
        if any(type(n) is not int or n < 0 for n in stats.values()):
            raise ValueError
    except (OSError, http.client.HTTPException):
        print("Network error or timeout. Try again later.", file=sys.stderr)
        return 1
    except (ValueError, KeyError, TypeError):
        print("Invalid or incomplete VirusTotal report.", file=sys.stderr)
        return 1
    finally:
        conn.close()

    print(f"HTTP 200: Report found for SHA-256 {digest}")
    print(f"Latest analysis ({sum(stats.values())} engine results)")
    print(f"  Malicious:  {stats['malicious']}")
    print(f"  Suspicious: {stats['suspicious']}")
    print(f"  Undetected: {stats.get('undetected', 'N/A')}")
    print(f"  Harmless:   {stats.get('harmless', 'N/A')}")
    if not stats["malicious"] and not stats["suspicious"]:
        print("No malicious or suspicious flags. File safety is not guaranteed.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sha256", help="64 hexadecimal characters")
    digest = parser.parse_args().sha256.strip().lower()
    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        parser.error("Expected a SHA-256 hash with exactly 64 hexadecimal characters.")

    key = os.getenv("VT_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isalnum():
        parser.error("Set VT_API_KEY to a valid VirusTotal API key.")
    return lookup(digest, key)


if __name__ == "__main__":
    sys.exit(main())
