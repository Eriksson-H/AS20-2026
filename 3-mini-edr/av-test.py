#!/usr/bin/env python3

#======================================================================
# ASSIGNMENT CODE - Control of operatingsystem
#======================================================================

# Import necessary modules
import platform
import hashlib
import time		# Import time module for delay
from pathlib import Path

# Determine the operating system
system = platform.system()

if system == "Windows":
    # Continue with Windows-specific code
    print("==========================================================")
    print("Windows detected. Script will continue..")
    print("==========================================================")
    print()

    # Display operating details
    print("==========================================================")
    print(
        f"[INFO] Operating system: {system} {platform.release()} "
        f"version: {platform.version()}"
    )

elif system == "Linux":
    # Exit if the script is run on Linux
    print(
        "Linux detected. This script is intended for Windows. "
        "Exiting now."
        )
    exit()

elif system == "Darwin":
    # Exit if the script is run on macOS
    print(
        "macOS detected. This script is intended for Windows. "
        "Exiting now."
        )
    exit()

else:
    # Exit if the script is run on an unknown operating system
    print(
        f"Unknown operativesystem ({system}). "
        "This script is intended for Windows. Exiting. "
    )
    exit()

# Writing AV test signature based on EICAR-testfile, 
# content is harmles and will not damage the system.


# Use raw string (r"...") so that \P is preserved exactly byte for byte
eicar_str = (
    r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"
)

# Calculate SHA-256 IOC and write out a clickable link to VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(
    f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}"
)
print("==========================================================")
print()

# Create a test file on the Desktop
file = Path.home() / "Desktop" / "AV-TEST-NOT-DANGEROUS.txt"

# Write the EICAR test string to the file
file.write_text(eicar_str)

# Display information about the created test file
print(f"[OK] Test file created: {file.name}")
print(f"[INFO] File location: {file.parent}")
print("==========================================================")
print("[INFO] Waiting for AV/EDR response (3 seconds).")

time.sleep(3)   	# Waiting a few seconds for AV/EDR response

print("[INFO] Checking test file status.")
print("==========================================================")

try:
    # Attempt to read the file content
    with open(file, "r") as f:
        file_content = f.read()

# Check if the content matches the EICAR signature
    if file_content == eicar_str:
        # If file still exists and 
        # the content matches the EICAR signature
        print("[!] Testfile is still present.")
        print("[!] Testfile is still readable.")
        print()
        print("Your AV/EDR solution did not detect the test file.")

    print("==========================================================")

except Exception as e:
    # If an error occurs here due to the file being deleted or 
    # moved.
    print("[!!!] File could not be read!")
    print("[!!!] AV has deleted/quarantined the file.")
    print()
    print(
        "[---] Your AV/EDR solution is working correctly- "
        "and protects against known virus signatures."
    )
    print()
