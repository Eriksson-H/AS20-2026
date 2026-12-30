#!/bin/bash

# This script gathers basic systeminformation (RECON)
#
# Can be used by following attacks: Relevant MITRE ATT&CK TECHNIQUES
#
# Author:       Henrik
# Last Update:  2026-12-19


# Colorcodes for a neat outdata in the terminal 
GREEN='\033[0;32m'
YELLOW='\033[0;33m'  
XX='\033[0m' # Resetting color


# Clear screen and displays a instructive banner
clear
echo -e "${YELLOW}**************************************************"
echo "  Welcome to my RECON-script for linux environment"
echo "  Runned by: $USER | Date: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "***************************************************${XX}" 


# 1 & 2. HARDWARE
echo -e "\n${GREEN}[+] HARDWARE (CPU & RAM)${XX}"
lscpu | grep "Model name" | sed 's/Model name:\s*/CPU: /'
free -m | awk '/^Mem:/ {print "RAM: " $3 " used by total of " $2}'

# 3. CURRENT USER
echo ""
echo -e "\n${GREEN}[+] CURRENT USER${XX}"
echo "$USER"

# 4. LOCAL USERACCOUNT
echo ""
echo -e "\n${GREEN}[+] LOCAL USERACCOUNT${XX}"
cat /etc/passwd

# 5. USERID AND GROUP
echo ""
echo -e "\n${GREEN}[+] USERID AND GROUP${XX}"
id -a

# 6. OS-VERSION
echo ""
echo -e "\n${GREEN}[+] OS-VERSION${XX}"
uname -a

# 7. LINUXDISTRO
echo ""
echo -e "\n${GREEN}[+] LINUXDISTRO${XX}"
cat /etc/os-release

# 8. DRIFTTIME
echo ""
echo -e "\n${GREEN}[+] DRIFTTIME${XX}"
echo "Drifttid: $(uptime -p)"

# 9. DISCSPACE
echo ""
echo -e "\n${GREEN}[+] DISCSPACE${XX}"
df -h

# 10. IP-ADDRESS
echo ""
echo -e "\n${GREEN}[+] IP-ADDRESS${XX}"
ip addr
echo ""

# två kommandon från LinPEAS enligt bonusuppgift 1.
echo ""
echo -e "\n${GREEN}[+] INFO & IDENTITY${XX}"
(id || (whoami && groups)) 2>/dev/null

echo ""
echo -e "\n${GREEN}[+] MAPING${XX}"
uname -a
