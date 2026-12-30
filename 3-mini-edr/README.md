# EXERCISE 3 - MINI-EDR
### Description

This exercise tests AV-detection using the EICAR testfile
and retrieves telemetry from Microsoft Defender.
![Skärmpdump](dump.png)

## Bonus exercise – VirusTotal hash lookup

This Python script checks a SHA-256 hash against the VirusTotal API and displays the detection results. It validates the hash format, handles common HTTP errors and retrieves the API key securely from an environment variable.

### How to run

1. Run the following command, paste your VirusTotal API key and press Enter.
   ```bash
   read -rs VT_API_KEY
   ```
2. Export the API key as an environment variable.
   ```bash
   export VT_API_KEY
   ```

2. Run the script:
   ```bash
   python3 vt_lookup.py
   ```

3. Paste a SHA-256 hash and press Enter.
4. The detection results will be displayed in the terminal.

## Bonus 2 exercise

Link to PR: [View test pull request](https://github.com/Eriksson-H/AS20-2026/pull/2)
