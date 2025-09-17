import os, cv2

# En muchos sistemas OpenCV puede abrir directamente el MJPEG de /video/{device_id}
SERVER = os.getenv("SERVER_URL", "http://IP_DEL_SERVIDOR:8000")
DEVICE_ID = os.getenv("DEVICE_ID", "cam1")

def main():
    url = f"{SERVER}/video/{DEVICE_ID}"
    print(f"Abriendo {url}. Presiona 'q' para salir.")
    cap = cv2.VideoCapture(url)
    if not cap.isOpened():
        print("No se pudo abrir el stream MJPEG con OpenCV. Prueba tools/viewer_latest_poll.py")
        return
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        cv2.imshow(f"mjpeg:{DEVICE_ID}", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
