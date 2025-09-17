import os, subprocess, time, requests

SERVER    = os.getenv("SERVER_URL", "http://IP_DEL_SERVIDOR:8000")
DEVICE_ID = os.getenv("DEVICE_ID", "camZero")
TOKEN     = os.getenv("INGEST_TOKEN", "supersecreto")

WIDTH  = os.getenv("WIDTH", "640")
HEIGHT = os.getenv("HEIGHT", "480")
FPS    = float(os.getenv("FPS", "5"))
QUALITY= os.getenv("JPEG_QUALITY", "70")

def grab_frame():
    cmd = [
        "fswebcam", "-q",
        "-r", f"{WIDTH}x{HEIGHT}",
        "--jpeg", QUALITY,
        "-S", "2",
        "--no-banner",
        "-"
    ]
    return subprocess.check_output(cmd)

def main():
    interval = 1.0 / max(FPS, 0.1)
    print(f"Enviando a {SERVER}/ingest/{DEVICE_ID} (≈{FPS} fps, {WIDTH}x{HEIGHT})")
    while True:
        t0 = time.time()
        try:
            jpg = grab_frame()
            files = {"frame": ("frame.jpg", jpg, "image/jpeg")}
            requests.post(
                f"{SERVER}/ingest/{DEVICE_ID}",
                params={"token": TOKEN},
                files=files,
                timeout=5
            )
        except Exception:
            time.sleep(1)
        dt = time.time() - t0
        if dt < interval:
            time.sleep(interval - dt)

if __name__ == "__main__":
    main()
