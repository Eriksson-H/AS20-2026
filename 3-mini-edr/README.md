# EXERCISE 3 - MINI-EDR
### Description

This exercise tests AV-detection using the EICAR testfile
and retrieves telemetry from Microsoft Defender.
![Skärmpdump](dump.png)

## Bonus exercise – VirusTotal hash lookup

`vt_lookup.py` checks a SHA-256 hash against the latest available VirusTotal
file report. It sends the hash to VirusTotal, without uploading the file.
Use Python 3.8 or later. No extra packages are required.

### Run from the repository root on Kali (Bash or Zsh)

Create a [VirusTotal Community account](https://www.virustotal.com/gui/join-us)
and copy your API key from the account menu. Run the first command on its own.
Paste the key at the hidden prompt and press Enter.

```sh
read -rs VT_API_KEY
```

Export the variable and look up the SHA-256 of an empty file as a test.

```sh
echo
export VT_API_KEY
python3 3-mini-edr/vt_lookup.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
unset VT_API_KEY
```

Replace the example with your own 64 hexadecimal characters. Invalid input
such as `python3 3-mini-edr/vt_lookup.py abc` is rejected before any request.
Keep the key out of source code, screenshots and Git history. In GitHub Actions,
map a repository secret to the environment variable `VT_API_KEY`.

### Interpret the result

The script sends one HTTPS GET to `/api/v3/files/{sha256}` with the key in
the `x-apikey` header. It does not retry automatically.

| HTTP status | Meaning |
| --- | --- |
| 200 | Report found. Check how many engines flagged the file as malicious or suspicious. |
| 401 | Check the API key. |
| 403 | Check account permissions. |
| 404 | No report found for this hash. |
| 429 | Stop requests and check the remaining quota before trying again. |

An undetected result means the engine did not detect a threat. Neither zero
detections nor a missing report proves the file is safe. The total includes
all engine results, including timeouts and unsupported file types.

Exit codes are 0 for a valid report (including detections), 1 for a failed
lookup and 2 for invalid input or missing credentials.

For automated runs, share the [public API quota](https://docs.virustotal.com/reference/public-vs-premium-api)
across jobs. Space requests at least 16 seconds apart and keep the total
within 500 requests per day. The script handles one hash per run and does
not track usage across runs.
