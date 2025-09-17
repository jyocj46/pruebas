import os, time, requests, numpy as np, cv2

SERVER = os.getenv("SERVER_URL", "http://IP_DEL_SERVIDOR:8000")
DEVICE_ID = os.getenv("DEVICE_ID", "cam1")
FPS = float(os.getenv("FPS", "10"))

def main():
    url = f"{SERVER}/latest/{DEVICE_ID}.jpg"
    interval = 1.0 / max(FPS, 0.1)
    print(f"Mostrando {url} (poll ~{FPS} FPS). Presiona 'q' para salir.")
    while True:
        t0 = time.time()
        try:
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                img = cv2.imdecode(np.frombuffer(r.content, np.uint8), cv2.IMREAD_COLOR)
                if img is not None:
                    cv2.imshow(f"latest:{DEVICE_ID}", img)
            else:
                img = None
        except Exception:
            pass
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
        dt = time.time() - t0
        if dt < interval:
            time.sleep(interval - dt)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
