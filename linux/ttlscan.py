#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import subprocess
import platform
import re
import sys
from datetime import datetime

# =========================
# BANNER
# =========================
BANNER = r"""
████████╗████████╗██╗      ███████╗ ██████╗ █████╗ ███╗   ██╗
╚══██╔══╝╚══██╔══╝██║      ██╔════╝██╔════╝██╔══██╗████╗  ██║
   ██║      ██║   ██║      ███████╗██║     ███████║██╔██╗ ██║
   ██║      ██║   ██║      ╚════██║██║     ██╔══██║██║╚██╗██║
   ██║      ██║   ███████╗ ███████║╚██████╗██║  ██║██║ ╚████║
   ╚═╝      ╚═╝   ╚══════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
"""

# =========================
# RED
# =========================
def hacer_ping(destino):
    sistema = platform.system().lower()
    comando = ["ping", "-c", "1", destino] if sistema != "windows" else ["ping", "-n", "1", destino]

    try:
        resultado = subprocess.check_output(
            comando,
            stderr=subprocess.DEVNULL,
            universal_newlines=True
        )
        ttl_match = re.search(r"ttl[=|:](\d+)", resultado.lower())
        return int(ttl_match.group(1)) if ttl_match else None
    except subprocess.CalledProcessError:
        return None


def estimar_ttl_inicial(ttl):
    if ttl is None:
        return None
    if ttl <= 64:
        return 64
    elif ttl <= 128:
        return 128
    else:
        return 255


def estimar_os(ttl_inicial):
    if ttl_inicial == 64:
        return "Linux / Unix"
    elif ttl_inicial == 128:
        return "Windows"
    elif ttl_inicial == 255:
        return "Cisco / Network device"
    return "Desconocido"


# =========================
# ANALISIS
# =========================
def analizar_comportamiento_ttl(ttl, saltos):
    if ttl is None or saltos is None:
        return "Desconocido", "No se pudo analizar el TTL"

    if saltos < 0:
        return "Anómalo", "TTL recibido mayor al inicial estimado"

    if saltos <= 5:
        return "Normal", "Destino cercano"
    elif saltos <= 15:
        return "Normal", "Distancia típica en Internet"
    elif saltos <= 25:
        return "Ligeramente alto", "Ruta algo larga"
    else:
        return "Anómalo", "Ruta inusualmente larga"


def detectar_nat_proxy_vpn(saltos, ttl_inicial):
    if saltos is None or ttl_inicial is None:
        return "Desconocido", "No evaluable"

    indicios = []

    if ttl_inicial == 64 and saltos > 15:
        indicios.append("TTL Linux con muchos saltos")

    if ttl_inicial == 128 and saltos > 20:
        indicios.append("TTL Windows con ruta larga")

    if ttl_inicial == 255 and saltos > 10:
        indicios.append("Dispositivo de red lejano")

    if indicios:
        return "Indicios detectados", "; ".join(indicios)
    return "No detectado", "Sin indicios claros"


def analizar_routing(saltos):
    if saltos is None:
        return "Desconocida", "Saltos no calculables"

    if saltos <= 20:
        return "Ruta normal", "Dentro de valores habituales"
    elif saltos <= 30:
        return "Ruta larga", "Más larga de lo normal"
    else:
        return "Ruta anómala", "Posible problema de routing"


def evaluar_riesgo(comportamiento, intermediarios):
    if comportamiento == "Anómalo" or "Indicios" in intermediarios:
        return "Medio"
    return "Bajo"


# =========================
# MAIN
# =========================
def main():
    print(BANNER)

    if len(sys.argv) < 2:
        destino = input("[?] Introduce dominio o IP: ").strip()
    else:
        destino = sys.argv[1]

    if not destino:
        print("[!] Destino no válido")
        sys.exit(1)

    print(f"[*] Analizando {destino}...\n")

    ttl = hacer_ping(destino)
    if ttl is None:
        print("[!] No se pudo obtener TTL (host no responde a ping)")
        sys.exit(1)

    ttl_inicial = estimar_ttl_inicial(ttl)
    saltos = ttl_inicial - ttl if ttl_inicial else None
    os_estimado = estimar_os(ttl_inicial)

    comportamiento, obs_ttl = analizar_comportamiento_ttl(ttl, saltos)
    presencia, obs_inter = detectar_nat_proxy_vpn(saltos, ttl_inicial)
    estado_ruta, obs_ruta = analizar_routing(saltos)
    riesgo = evaluar_riesgo(comportamiento, presencia)

    print(f"[+] TTL recibido            : {ttl}")
    print(f"[+] TTL inicial estimado    : {ttl_inicial}")
    print(f"[+] Saltos (hops)           : {saltos}")
    print(f"[+] Sistema estimado        : {os_estimado}")
    print(f"[+] Estado de ruta          : {estado_ruta}")
    print(f"[+] Intermediarios          : {presencia}")
    print(f"[+] Riesgo                  : {riesgo}\n")

    print("[i] Observaciones:")
    print(f"    - {obs_ttl}")
    print(f"    - {obs_inter}")
    print(f"    - {obs_ruta}\n")

    print("[✓] Análisis completado")


if __name__ == "__main__":
    main()
