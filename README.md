# 🧠 TTLScan — Análisis de TTL para Diagnóstico y Seguridad de Redes

```
                                    ████████╗████████╗██╗      ███████╗ ██████╗ █████╗ ███╗   ██╗
                                    ╚══██╔══╝╚══██╔══╝██║      ██╔════╝██╔════╝██╔══██╗████╗  ██║
                                       ██║      ██║   ██║      ███████╗██║     ███████║██╔██╗ ██║
                                       ██║      ██║   ██║      ╚════██║██║     ██╔══██║██║╚██╗██║
                                       ██║      ██║   ███████╗ ███████║╚██████╗██║  ██║██║ ╚████║
                                       ╚═╝      ╚═╝   ╚══════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```

---

## 📡 ¿Qué es el TTL y por qué es importante?

**TTL (Time To Live)** es un valor incluido en los paquetes IP que indica el **número máximo de saltos (routers)** que puede atravesar un paquete antes de ser descartado.

👉 Su objetivo principal es **evitar bucles infinitos en la red** cuando existen errores de routing.

---

## 🔍 TTL en el comando `ping`

Al ejecutar `ping`, obtenemos tres valores clave:

- **Bytes** → Tamaño del paquete enviado/recibido
- **Time** → Tiempo de ida y vuelta (latencia)
- **TTL** → Saltos restantes del paquete

### 📌 Ejemplo práctico

```
Haciendo ping a google.com [142.250.185.14] con 32 bytes de datos:
Respuesta desde 142.250.185.14: bytes=32 tiempo=14ms TTL=117
Respuesta desde 142.250.185.14: bytes=32 tiempo=14ms TTL=117
Respuesta desde 142.250.185.14: bytes=32 tiempo=15ms TTL=117
Respuesta desde 142.250.185.14: bytes=32 tiempo=14ms TTL=117
```

### 📊 Estadísticas del ping

```
Paquetes: enviados = 4, recibidos = 4, perdidos = 0 (0% perdidos)
Mínimo = 14ms | Máximo = 15ms | Media = 14ms
```

---

## 🧮 ¿Cómo se calcula el TTL?

Cada sistema operativo define un **TTL inicial**:

- Windows → 128
- Linux / macOS → 64
- Routers → 255

📉 Cada router que atraviesa el paquete **resta 1 al TTL**.

Ejemplo:

```
TTL inicial: 128
TTL recibido: 117
Saltos realizados: 11 routers
```

---

## 🧠 ¿Para qué sirve analizar el TTL?

### 🔁 Evitar bucles en la red
- Impide que los paquetes circulen indefinidamente.

### 🗺️ Medir distancia de red
- Estima cuántos routers hay hasta el destino.

### 🚨 Diagnóstico de rutas anómalas
- TTL extraño puede indicar NAT, túneles o mala configuración.

### 🧭 Base de `traceroute / tracert`
- Permite mapear el camino completo hacia un host.

### 🕵️ Detección de intermediarios
- Proxies, VPNs o firewalls pueden alterar el TTL esperado.

### 🖥️ Estimación básica del sistema operativo (orientativo)

```
100–128 → 🖥️ Probablemente Windows
50–64   → 🐧 Probablemente Linux / Unix / macOS
200–255 → 📡 Router o dispositivo de red
```

### 🔐 Señal ligera de seguridad
- Algunos firewalls usan TTL para filtrar tráfico sospechoso.

---

## ⚠️ Aclaraciones importantes

❌ TTL **NO** es tiempo
❌ TTL **NO** es velocidad
❌ TTL **NO** es calidad de conexión

✔️ Combinado con `ping` y `tracert` es una **herramienta potente de diagnóstico y análisis de red**.

---

## 🔎 TTL en `ping` vs `tracert`

### `ping`

```
Respuesta desde 142.250.190.46: bytes=32 tiempo=14ms TTL=117
```

### `tracert`

```
Traza a google.com [142.250.190.46] sobre un máximo de 30 saltos:

1   1 ms   1 ms   1 ms   192.168.1.1
2  10 ms   9 ms  11 ms   100.64.0.1
3  14 ms  14 ms  14 ms   142.250.190.46
```

📌 `ping` muestra el TTL restante
📌 `tracert` muestra **cada salto intermedio**

---

## 🛠️ TTLScan — Herramienta de Análisis TTL

TTLScan es una herramienta ligera para analizar TTL y generar una **ficha técnica de diagnóstico**.

### 📋 Ficha de análisis TTL

- Destino / IP analizada
- TTL obtenido
- TTL inicial estimado
- Número de saltos
- Distancia estimada
- Ruta normal o anómala
- Posibles problemas de routing
- NAT / Proxy / VPN detectado
- Sistema operativo probable
- Uso de túneles
- Comportamiento del TTL
- Riesgo o indicio de seguridad
- Herramienta utilizada
- Observaciones adicionales

---

## 📦 Requisitos

- Python 3
- `reportlab`

```
pip install reportlab
```

(Solo necesario en Windows para generación de reportes)

---
## 🪟 Instalación en Windows

✔️ Ejecutar el instalador `.exe`

![Vista de la GUI](ruta/a/tu-imagen.png)


---

## 🐧 Instalación en Linux

### 🛠️ Paso a paso

1️⃣ Dar permisos al instalador
```
chmod +x install.sh
```

2️⃣ Ejecutar como root
```
sudo ./install.sh
```

---

## 🚀 Uso

### Analizar una IP o dominio
```
ttlscan google.com
```
![Vista de la SHELL](ruta/a/tu-imagen.png)

### Modo interactivo
```
ttlscan
```

---

## 🧹 Desinstalación manual

```
sudo rm /usr/local/bin/ttlscan
```

---

🧠 *TTLScan no es hacking, es **conocimiento de red aplicado***

