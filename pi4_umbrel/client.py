import os, time
import cv2
import requests

SERVER = os.getenv("SERVER_URL", "http://127.0.0.1:8000")
DEVICE_ID = os.getenv("DEVICE_ID", "camA")
TOKEN = os.getenv("INGEST_TOKEN", "supersecreto")
VIDEO_DEV = os.getenv("VIDEO_DEV", "/dev/video0")

WIDTH = int(os.getenv("WIDTH", "640"))
HEIGHT = int(os.getenv("HEIGHT", "480"))
FPS = float(os.getenv("FPS", "10"))
JPEG_QUALITY = int(os.getenv("JPEG_QUALITY", "70"))

def main():
    cap = cv2.VideoCapture(VIDEO_DEV, cv2.CAP_V4L2)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, HEIGHT)
    cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*"MJPG"))
    try:
        cap.set(cv2.CAP_PROP_FPS, FPS)
    except Exception:
        pass

    if not cap.isOpened():
        print(f"No se pudo abrir {VIDEO_DEV}")
        return

    session = requests.Session()
    interval = 1.0 / max(FPS, 0.1)

    print(f"[{DEVICE_ID}] {VIDEO_DEV} -> {SERVER}/ingest/{DEVICE_ID} ({WIDTH}x{HEIGHT}@{FPS})")
    while True:
        t0 = time.time()
        ok, frame = cap.read()
        if not ok:
            time.sleep(0.5)
            continue

        ok, buf = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), JPEG_QUALITY])
        if not ok:
            continue

        try:
            files = {"frame": ("frame.jpg", buf.tobytes(), "image/jpeg")}
            r = session.post(
                f"{SERVER}/ingest/{DEVICE_ID}",
                params={"token": TOKEN},
                files=files,
                timeout=5,
            )
            if r.status_code != 200:
                print(f"[{DEVICE_ID}] Error servidor: {r.status_code} {r.text}")
        except requests.RequestException as e:
            print(f"[{DEVICE_ID}] Error de red: {e}")
            time.sleep(1)

        dt = time.time() - t0
        if dt < interval:
            time.sleep(interval - dt)

if __name__ == "__main__":
    main()
