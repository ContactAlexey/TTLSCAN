```
                        ████████╗████████╗██╗      ███████╗ ██████╗ █████╗ ███╗   ██╗
                        ╚══██╔══╝╚══██╔══╝██║      ██╔════╝██╔════╝██╔══██╗████╗  ██║
                           ██║      ██║   ██║      ███████╗██║     ███████║██╔██╗ ██║
                           ██║      ██║   ██║      ╚════██║██║     ██╔══██║██║╚██╗██║
                           ██║      ██║   ███████╗ ███████║╚██████╗██║  ██║██║ ╚████║
                           ╚═╝      ╚═╝   ╚══════╝ ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```

# TTL Analysis for Network Diagnostics and Security
---

## 📡 What is TTL and why is it important?

**TTL (Time To Live)** is a value included in IP packets that indicates the **maximum number of hops (routers)** a packet can traverse before being discarded.

👉 Its main purpose is to **prevent infinite routing loops** when routing errors exist.

---

## 🔍 TTL in the `ping` command

When running `ping`, we obtain three key values:

- **Bytes** → Size of the sent/received packet  
- **Time** → Round-trip time (latency)  
- **TTL** → Remaining hops of the packet  

### 📌 Practical example

Pinging google.com [142.250.185.14] with 32 bytes of data:
Reply from 142.250.185.14: bytes=32 time=14ms TTL=117
Reply from 142.250.185.14: bytes=32 time=14ms TTL=117
Reply from 142.250.185.14: bytes=32 time=15ms TTL=117
Reply from 142.250.185.14: bytes=32 time=14ms TTL=117


### 📊 Ping statistics

Packets: sent = 4, received = 4, lost = 0 (0% loss)
Minimum = 14ms | Maximum = 15ms | Average = 14ms


---

## 🧮 How is TTL calculated?

Each operating system defines an **initial TTL**:

- Windows → 128  
- Linux / macOS → 64  
- Routers → 255  

📉 Each router the packet passes through **subtracts 1 from the TTL**.

Example:

Initial TTL: 128
Received TTL: 117
Hops taken: 11 routers


---

## 🧠 What is TTL analysis used for?

### 🔁 Preventing network loops
- Stops packets from circulating indefinitely.

### 🗺️ Measuring network distance
- Estimates how many routers exist between you and the destination.

### 🚨 Diagnosing anomalous routes
- Unusual TTL values may indicate NAT, tunnels, or misconfiguration.

### 🧭 Basis of `traceroute / tracert`
- Allows mapping the full path to a host.

### 🕵️ Detecting intermediaries
- Proxies, VPNs, or firewalls may alter the expected TTL.

### 🖥️ Basic operating system estimation (indicative)

100–128 → 🖥️ Likely Windows
50–64 → 🐧 Likely Linux / Unix / macOS
200–255 → 📡 Router or network device


### 🔐 Lightweight security signal
- Some firewalls use TTL to filter suspicious traffic.

---

## ⚠️ Important clarifications

❌ TTL is **NOT** time  
❌ TTL is **NOT** speed  
❌ TTL is **NOT** connection quality  

✔️ Combined with `ping` and `tracert`, it is a **powerful network diagnostic and analysis tool**.

---

## 🔎 TTL in `ping` vs `tracert`

### `ping`

Reply from 142.250.190.46: bytes=32 time=14ms TTL=117


### `tracert`

Tracing route to google.com [142.250.190.46] over a maximum of 30 hops:

1 1 ms 1 ms 1 ms 192.168.1.1
2 10 ms 9 ms 11 ms 100.64.0.1
3 14 ms 14 ms 14 ms 142.250.190.46


📌 `ping` shows the remaining TTL  
📌 `tracert` shows **each intermediate hop**

---

## 🛠️ TTLScan — TTL Analysis Tool

TTLScan is a lightweight tool to analyze TTL and generate a **technical diagnostic report**.

### 📋 TTL analysis report

- Destination / analyzed IP  
- Observed TTL  
- Estimated initial TTL  
- Number of hops  
- Estimated distance  
- Normal or anomalous route  
- Possible routing issues  
- NAT / Proxy / VPN detected  
- Probable operating system  
- Tunnel usage  
- TTL behavior  
- Risk or security indication  
- Tool used  
- Additional observations  

---

## 📦 Requirements

- Python 3  
- `reportlab`

pip install reportlab


(Only required on Windows for report generation)

---

## 🪟 Installation on Windows

✔️ Run the `.exe` installer  

![GUI view](windows/uso1.png)

---

## 🐧 Installation on Linux

### 🛠️ Step by step

1️⃣ **Clone the repository**

   First, clone the repository using `git`:

   ```bash
   git clone https://github.com/ContactAlexey/TTL_SCAN.git
   cd ../ttlscan/linux
  ```
1️⃣ Grant execution permissions

```
chmod +x installer.sh
```


2️⃣ Run as root

```
sudo ./installer.sh
```


---

## 🚀 Usage

### Analyze an IP or domain
```
ttlscan google.com
```

![Shell view](ruta/a/tu-imagen.png)

### Interactive mode
```
ttlscan
```

---

## 🧹 Manual uninstallation
```
sudo rm /usr/local/bin/ttlscan
```

---

🧠 *TTLScan is not hacking — it’s **applied networking knowledge*** 

