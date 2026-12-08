import socket, threading, time, os
from datetime import datetime
def log(m):
    t=datetime.now().strftime("%H:%M:%S")
    print(f"[{t}] {m}")
def honey(port):
    try:
        s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(('0.0.0.0', port)); s.listen(5)
        log(f"[HONEYPOT] Port {port} AKTIF")
        while True:
            c,a=s.accept()
            log(f"[HONEYPOT] NYANGKUT! {a[0]} nyoba port {port}")
            try: c.send(b"220 Welcome\r\n"); c.close()
            except: pass
    except Exception as e: log(f"Port {port} gagal: {e}")
def spider():
    try:
        s=socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(('0.0.0.0', 8000)); s.listen(5)
        log("[SPIDERPOT] Port 8000 AKTIF")
        while True:
            c,a=s.accept()
            log(f"[SPIDERPOT] BOT NYANGKUT dari {a[0]}")
            try: c.send(b"HTTP/1.1 200 OK\r\n\r\n<html><body><h1>Admin Login</h1></body></html>"); c.close()
            except: pass
    except Exception as e: log(f"Spider gagal: {e}")
def ddos():
    while True:
        time.sleep(10)
        try:
            out=os.popen("ss -t | wc -l").read().strip()
            log(f"[ANTI-DDOS] Koneksi: {out}")
        except: pass
for p in [8888,4444,5555,9999,2323]:
    threading.Thread(target=honey, args=(p,), daemon=True).start()
threading.Thread(target=spider, daemon=True).start()
threading.Thread(target=ddos, daemon=True).start()
log("SOC AKTIF di Codespaces!")
while True: time.sleep(1)
