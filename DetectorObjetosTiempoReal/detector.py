"""
Detector de objetos en tiempo real
Tecnologias: Python, OpenCV y Ultralytics YOLO.
Uso: python detector.py
Salir: tecla Q o ESC
"""

import argparse
import time
from collections import Counter

import cv2
from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(
        description="Detector general de objetos en tiempo real con webcam."
    )
    parser.add_argument("--camera", type=int, default=0,
                        help="Indice de la camara (por defecto: 0).")
    parser.add_argument("--model", default="yolov8n.pt",
                        help="Modelo YOLO (por defecto: yolov8n.pt).")
    parser.add_argument("--confidence", type=float, default=0.45,
                        help="Confianza minima entre 0 y 1 (por defecto: 0.45).")
    parser.add_argument("--width", type=int, default=1280,
                        help="Ancho solicitado para la webcam.")
    parser.add_argument("--height", type=int, default=720,
                        help="Alto solicitado para la webcam.")
    return parser.parse_args()


def main():
    args = parse_args()

    if not 0 <= args.confidence <= 1:
        raise SystemExit("El nivel de confianza debe estar entre 0 y 1.")

    print("Cargando modelo de deteccion...")
    # La primera ejecucion descarga automaticamente el archivo del modelo.
    model = YOLO(args.model)

    camera = cv2.VideoCapture(args.camera)
    if not camera.isOpened():
        raise SystemExit(
            "No se pudo abrir la camara. Cierra otras aplicaciones que la usen "
            "o prueba: python detector.py --camera 1"
        )

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, args.width)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, args.height)

    window_name = "Detector de objetos en tiempo real"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

    previous_time = time.time()
    fps = 0.0

    print("Detector iniciado. Presiona Q o ESC para salir.")

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("No se pudo leer un fotograma de la camara.")
                break

            # Ejecutar la deteccion sobre el fotograma actual.
            results = model.predict(
                source=frame,
                conf=args.confidence,
                verbose=False
            )
            result = results[0]

            # Imagen con cuadros, nombres y confianza dibujados por YOLO.
            annotated = result.plot()

            boxes = result.boxes
            count = len(boxes) if boxes is not None else 0

            # Contar objetos por clase.
            class_counts = Counter()
            if boxes is not None and boxes.cls is not None:
                for class_id in boxes.cls.tolist():
                    class_name = model.names[int(class_id)]
                    class_counts[class_name] += 1

            # Calcular FPS aproximados.
            current_time = time.time()
            elapsed = current_time - previous_time
            if elapsed > 0:
                instant_fps = 1.0 / elapsed
                fps = instant_fps if fps == 0 else (0.85 * fps + 0.15 * instant_fps)
            previous_time = current_time

            # Panel informativo.
            cv2.rectangle(annotated, (10, 10), (370, 112), (25, 25, 25), -1)
            cv2.putText(annotated, f"Objetos detectados: {count}",
                        (22, 38), cv2.FONT_HERSHEY_SIMPLEX, 0.68,
                        (0, 255, 0), 2, cv2.LINE_AA)
            cv2.putText(annotated, f"FPS: {fps:.1f}",
                        (22, 68), cv2.FONT_HERSHEY_SIMPLEX, 0.62,
                        (255, 255, 255), 2, cv2.LINE_AA)

            summary = ", ".join(
                f"{name}: {amount}" for name, amount in class_counts.most_common(3)
            )
            if not summary:
                summary = "Ningun objeto reconocido"
            # Limitar el texto para que no salga de la ventana.
            if len(summary) > 43:
                summary = summary[:40] + "..."
            cv2.putText(annotated, summary,
                        (22, 96), cv2.FONT_HERSHEY_SIMPLEX, 0.48,
                        (255, 255, 255), 1, cv2.LINE_AA)

            cv2.imshow(window_name, annotated)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q") or key == 27:
                break

    except KeyboardInterrupt:
        print("\nDeteccion detenida por el usuario.")
    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("Camara liberada. Programa finalizado.")


if __name__ == "__main__":
    main()
