import tkinter as tk
from tkinter import messagebox, filedialog
import subprocess
import platform
import re
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime
from pathlib import Path

# ==================================================
# NETWORK FUNCTIONS
# ==================================================

def do_ping(target):
    system_name = platform.system().lower()
    command = ["ping", "-n", "1", target] if system_name == "windows" else ["ping", "-c", "1", target]

    try:
        result = subprocess.check_output(command, universal_newlines=True)
        ttl_match = re.search(r"ttl[=|:](\d+)", result.lower())
        return int(ttl_match.group(1)) if ttl_match else None
    except:
        return None


def estimate_initial_ttl(ttl):
    if ttl is None:
        return None
    if ttl <= 64:
        return 64
    elif ttl <= 128:
        return 128
    else:
        return 255


def estimate_os(initial_ttl):
    if initial_ttl == 64:
        return "Linux / Unix"
    elif initial_ttl == 128:
        return "Windows"
    elif initial_ttl == 255:
        return "Cisco / network device"
    return "Unknown"


# ==================================================
# ANALYSIS
# ==================================================

def analyze_ttl_behavior(ttl, hops):
    if ttl is None or hops is None:
        return "Unknown", "TTL could not be analyzed."

    if hops < 0:
        return "Anomalous", "Received TTL is higher than estimated initial TTL."

    if hops <= 5:
        return "Normal", "Destination is close with few hops."
    elif hops <= 15:
        return "Normal", "Typical Internet distance."
    elif hops <= 25:
        return "Slightly high", "Route is a bit long but acceptable."
    else:
        return "Anomalous", "Unusually high number of hops."


def detect_nat_proxy_vpn(hops, initial_ttl):
    if hops is None or initial_ttl is None:
        return "Unknown", "Could not evaluate presence of intermediaries."

    indications = []

    if initial_ttl == 64 and hops > 15:
        indications.append("Linux TTL with many hops.")

    if initial_ttl == 128 and hops > 20:
        indications.append("Windows TTL with long route.")

    if initial_ttl == 255 and hops > 10:
        indications.append("Distant network device or rerouted traffic.")

    if indications:
        return "Indications detected", " ".join(indications)
    else:
        return "Not detected", "No clear evidence of NAT, proxy, or VPN."


def analyze_routing(hops):
    if hops is None:
        return "Unknown", "Could not calculate hops."

    if hops <= 20:
        return "Normal route", "Route within typical values."
    elif hops <= 30:
        return "Long route", "Longer than usual route."
    else:
        return "Anomalous route", "Possible routing problem or detour."


def evaluate_risk(behavior, intermediaries):
    if behavior == "Anomalous" or "Indications" in intermediaries:
        return "Medium"
    return "Low"


# ==================================================
# PDF
# ==================================================

def save_pdf(data):
    # Automatic filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    default_name = f"ttlscan_{timestamp}.pdf"

    path = filedialog.asksaveasfilename(
        initialfile=default_name,
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")]
    )
    if not path:
        return

    c = canvas.Canvas(path, pagesize=A4)
    width, height = A4

    # ---------- HEADER ----------
    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, height - 50, "TTL Analysis Report")

    c.setLineWidth(2)
    c.line(50, height - 60, width - 50, height - 60)

    c.setFont("Helvetica", 10)
    c.drawRightString(
        width - 50,
        height - 45,
        f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    )

    # ---------- SUMMARY BLOCK ----------
    y = height - 100
    c.setLineWidth(1)
    c.rect(50, y - 80, width - 100, 70)

    c.setFont("Helvetica-Bold", 11)
    c.drawString(60, y - 20, "Technical Summary")

    c.setFont("Helvetica", 10)
    c.drawString(60, y - 40, f"Target / IP: {data.get('Target / IP analyzed', '')}")
    c.drawString(60, y - 55, f"TTL received: {data.get('TTL obtained', '')}")
    c.drawString(300, y - 40, f"Hops: {data.get('Hops (routers)', '')}")
    c.drawString(300, y - 55, f"Risk: {data.get('Security risk / indication', '')}")

    # ---------- DETAIL ----------
    y -= 120
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Analysis Details")
    y -= 15
    c.line(50, y, width - 50, y)

    y -= 20
    c.setFont("Helvetica", 10)

    detail_fields = [
        "Estimated initial TTL",
        "Estimated distance to target",
        "Normal / anomalous route",
        "Possible routing issues",
        "Presence of NAT / Proxy / VPN",
        "Possible target operating system",
        "Use of tunnels or intermediaries",
        "TTL behavior",
        "Tool used"
    ]

    for field in detail_fields:
        value = data.get(field, "")
        c.drawString(60, y, f"{field}:")
        c.drawString(250, y, str(value))
        y -= 18

        if y < 100:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 80

    # ---------- OBSERVATIONS ----------
    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Observations")
    y -= 15
    c.line(50, y, width - 50, y)
    y -= 20

    c.setFont("Helvetica", 10)
    text = c.beginText(60, y)
    text.setLeading(14)

    observations = data.get("Additional observations", "")
    for line in observations.split("|"):
        text.textLine(line.strip())

    c.drawText(text)

    # ---------- FOOTER ----------
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(
        width / 2,
        30,
        "Report automatically generated by TTL Analyzer"
    )

    c.save()
    messagebox.showinfo("PDF", "PDF report generated successfully")


# ==================================================
# GUI
# ==================================================

def analyze():
    target = entry_target.get().strip()
    if not target:
        messagebox.showwarning("Error", "Enter a target or IP")
        return

    text_result.delete("1.0", tk.END)
    text_result.insert(tk.END, "Analyzing...\n")

    ttl = do_ping(target)
    if ttl is None:
        messagebox.showerror(
            "Error",
            "Could not obtain TTL.\n"
            "Check that the target exists and allows ping."
        )
        return

    initial_ttl = estimate_initial_ttl(ttl)
    hops = initial_ttl - ttl if initial_ttl else None
    estimated_os = estimate_os(initial_ttl)

    behavior, ttl_obs = analyze_ttl_behavior(ttl, hops)
    intermediaries, inter_obs = detect_nat_proxy_vpn(hops, initial_ttl)
    route_status, route_obs = analyze_routing(hops)
    risk = evaluate_risk(behavior, intermediaries)

    observations = " | ".join([ttl_obs, inter_obs, route_obs])

    data.clear()
    data.update({
        "Target / IP analyzed": target,
        "TTL obtained": ttl,
        "Estimated initial TTL": initial_ttl,
        "Hops (routers)": hops if hops is not None else "Not calculable",
        "Estimated distance to target": f"{hops} hops" if hops is not None else "Unknown",
        "Normal / anomalous route": route_status,
        "Possible routing issues": route_obs,
        "Presence of NAT / Proxy / VPN": intermediaries,
        "Possible target operating system": estimated_os,
        "Use of tunnels or intermediaries": intermediaries,
        "TTL behavior": behavior,
        "Security risk / indication": risk,
        "Tool used": "ping",
        "Additional observations": observations
    })

    text_result.delete("1.0", tk.END)
    for k, v in data.items():
        text_result.insert(tk.END, f"{k}:\n  {v}\n\n")


# ------------------ Window ------------------
def center_window(window, width, height):
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)

    window.geometry(f"{width}x{height}+{x}+{y}")


window = tk.Tk()
window.title("TTL SCAN - Network Analyzer")
WIDTH = 820
HEIGHT = 700
center_window(window, WIDTH, HEIGHT)
window.configure(bg="#f4f6f8")

# Relative path to current file
BASE_DIR = Path(__file__).resolve().parent
icon_path = BASE_DIR / "logo_azul.png"  # or logo.ico

icon = tk.PhotoImage(file=icon_path)
window.iconphoto(True, icon)

# ------------------ Header ------------------
header = tk.Frame(window, bg="#1f2933", height=60)
header.pack(fill="x")

tk.Label(
    header,
    text="TTL SCAN",
    font=("Segoe UI", 18, "bold"),
    fg="white",
    bg="#1f2933"
).pack(side="left", padx=20)

tk.Label(
    header,
    text="Network Analyzer",
    font=("Segoe UI", 11),
    fg="#cbd5e1",
    bg="#1f2933"
).pack(side="left")

# ------------------ Content ------------------
content = tk.Frame(window, bg="#f4f6f8")
content.pack(fill="both", expand=True, padx=20, pady=15)

# ---- Input ----
input_frame = tk.LabelFrame(
    content,
    text="Target",
    font=("Segoe UI", 10, "bold"),
    bg="#f4f6f8"
)
input_frame.pack(fill="x", pady=10)

entry_target = tk.Entry(input_frame, font=("Segoe UI", 11))
entry_target.pack(side="left", fill="x", expand=True, padx=10, pady=10)

btn_analyze = tk.Button(
    input_frame,
    text="Analyze",
    font=("Segoe UI", 10, "bold"),
    bg="#2563eb",
    fg="white",
    padx=15,
    command=analyze
)
btn_analyze.pack(side="right", padx=10)

# ---- Results ----
results_frame = tk.LabelFrame(
    content,
    text="Analysis Results",
    font=("Segoe UI", 10, "bold"),
    bg="#f4f6f8"
)
results_frame.pack(fill="both", expand=True, pady=10)

scroll = tk.Scrollbar(results_frame)
scroll.pack(side="right", fill="y")

text_result = tk.Text(
    results_frame,
    font=("Consolas", 10),
    wrap="word",
    yscrollcommand=scroll.set,
    bg="white"
)
text_result.pack(fill="both", expand=True, padx=10, pady=10)
scroll.config(command=text_result.yview)

# ---- PDF Button ----
btn_pdf = tk.Button(
    content,
    text="Save report as PDF",
    font=("Segoe UI", 10, "bold"),
    bg="#16a34a",
    fg="white",
    padx=20,
    command=lambda: save_pdf(data)
)
btn_pdf.pack(pady=10)

data = {}

window.mainloop()
