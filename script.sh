#!/bin/bash
echo "============================================"
echo " SYSTEMINFO - LINUX"
echo "============================================"

# Detta skript samlar in grundläggande systeminformation (RECON)
#
# Kan användas för följande attacker:
#
# Author:       Frans Schartau
# Last Update:  2026-12-14


# Färgkoder för snyggare utdata i terminalen 
GREEN='\033[0;32m'
YELLOW='\033[0;33m'  
XX='\033[0m' # Återställer färg


# Rensa skärmen och skriv ut en tydlig banner
clear
echo -e "${YELLOW}******************niå********************************"
echo "  Välkommen till mitt RECON-skript för Linux-miljö"
echo "  Körs av: $USER | Datum: $(date '+%Y-%m-%d %H:%M:%S')"
echo -e "***************************************************${XX}" 


# 1 & 2. HÅRDVARA
echo -e "\n${GREEN}[+] HÅRDVARA (CPU & RAM)${XX}"
lscpu | grep "Model name" | sed 's/Model name:\s*/CPU: /'
free -h | awk '/^Mem:/ {print "RAM: " $3 " använt av totalt " $2}'

# 3. AKTUELL ANVÄNDARE
echo""
echo -e "\n${GREEN}[+] AKTUELL ANVÄNDARE${XX}"
echo "$USER"

# 4. ANTAL KONTON MED SHELL
echo ""
echo -e "\n${GREEN}[+] ANTAL KONTON MED SHELL${XX}"
cat /etc/passwd | grep -c "sh$"

# 5. SKRIVER UT EFFEKTIV ANVÄNDARE
echo ""
echo -e "\n${GREEN}[+] SKRIVER UT EFFEKTIV ANVÄNDARE${XX}"
id -u

# 6. OPERATIVSYSTEM
echo""
echo -e "\n${GREEN}[+] OPERATIVSYSTEM${XX}"
uname -s

# 7. LINUXDISTRIBUTION
echo ""
echo -e "\n${GREEN}[+] LINUXDISTRIBUTION${XX}"
cat /etc/os-release | grep "^PRETTY_NAME="

# 8. DRIFTTID
echo ""
echo -e "\n${GREEN}[+] DRIFTTID${XX}"
echo "Drifttid: $(uptime -p)"

# 9. DISKUTRYMME DEV
echo ""
echo -e "\n${GREEN}[+] DISKUTRYMME DEV${XX}"
df -h | grep "dev$"

# 10. LOOPBACKADRESS
echo ""
echo -e "\n${GREEN}[+] LOOPBACKADRESS${XX}"
ip addr | grep "lo$"
