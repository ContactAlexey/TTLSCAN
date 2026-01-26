#!/bin/bash

echo "======================================="
echo "   TTL SCAN - Kali Linux Installer"
echo "======================================="

# Check root
if [ "$EUID" -ne 0 ]; then
    echo "[!] Ejecuta como root:"
    echo "    sudo ./install.sh"
    exit 1
fi

# Check python3
if ! command -v python3 &> /dev/null; then
    echo "[!] python3 no está instalado"
    echo "    apt install python3 -y"
    exit 1
fi

# Check ping
if ! command -v ping &> /dev/null; then
    echo "[!] ping no está instalado"
    echo "    apt install iputils-ping -y"
    exit 1
fi

echo "[*] Instalando TTLSCAN..."

# Permissions
chmod +x ttlscan.py

# Move binary
cp ttlscan.py /usr/local/bin/ttlscan

# Ensure executable
chmod +x /usr/local/bin/ttlscan

echo ""
echo "[✓] Instalación completada"
echo ""
echo "Uso:"
echo "  ttlscan <IP | dominio>"
echo ""
echo "Ejemplo:"
echo "  ttlscan 8.8.8.8"
echo ""
