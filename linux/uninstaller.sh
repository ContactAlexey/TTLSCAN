#!/bin/bash

echo "======================================="
echo "   TTL SCAN - Kali Linux Uninstaller"
echo "======================================="

# Check root
if [ "$EUID" -ne 0 ]; then
    echo "[!] Ejecuta como root:"
    echo "    sudo ./uninstall.sh"
    exit 1
fi

echo "[*] Desinstalando TTLSCAN..."

# Remove binary
if [ -f /usr/local/bin/ttlscan ]; then
    rm /usr/local/bin/ttlscan
    echo "[✓] Binario ttlscan eliminado"
else
    echo "[!] No se encontró el binario ttlscan"
fi

# Check if ttlscan.py exists in the current directory
if [ -f ttlscan.py ]; then
    echo "[*] El archivo ttlscan.py aún está presente en el directorio actual."
    echo "    Puedes eliminarlo manualmente si lo deseas."
else
    echo "[✓] El archivo ttlscan.py no se encuentra en el directorio actual."
fi

echo "[✓] Desinstalación completada"
