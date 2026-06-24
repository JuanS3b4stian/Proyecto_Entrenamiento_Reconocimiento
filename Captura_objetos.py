import cv2
import os
import imutils
import tkinter as tk
from tkinter import simpledialog, messagebox
from config import (
    CAPTURE_BOX_SIZE,
    CAPTURE_GUIDE,
    CAMERA_HEIGHT,
    CAMERA_WIDTH,
    CLASS_FOLDERS,
    DATA_DIR,
    TARGET_IMAGE_SIZE,
)

base_path = str(DATA_DIR)

def crear_carpeta(nombre):
    ruta_carpeta = os.path.join(base_path, nombre)
    if not os.path.exists(ruta_carpeta):
        os.makedirs(ruta_carpeta)
        print(f"Carpeta creada: {ruta_carpeta}")
    else:
        print(f"Carpeta ya existente: {ruta_carpeta}")
    return ruta_carpeta

def capturar_datos(nombre, num_imagenes=300):
    ruta_carpeta = crear_carpeta(nombre)
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAMERA_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAMERA_HEIGHT)
    count = 0

    recuadro_w, recuadro_h = CAPTURE_BOX_SIZE, CAPTURE_BOX_SIZE
    x_start = (CAMERA_WIDTH - recuadro_w) // 2
    y_start = (CAMERA_HEIGHT - recuadro_h) // 2

    print("Presiona 's' para detener la captura.")
    print("Presiona 'c' para capturar una imagen dentro del recuadro.")
    print("Recomendaciones:")
    for guide in CAPTURE_GUIDE:
        print(f"- {guide}")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error al acceder a la cámara.")
            break

        frame = imutils.resize(frame, width=CAMERA_WIDTH)
        aux_frame = frame.copy()

        # Dibujar el recuadro verde fijo
        cv2.rectangle(frame, (x_start, y_start), (x_start + recuadro_w, y_start + recuadro_h), (0, 255, 0), 2)

        # Texto en pantalla para instrucciones y conteo
        cv2.putText(frame, f"Capturando {nombre} - Imagen {count}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
        cv2.putText(frame, "'c' captura | 's' sale | Mantén el objeto dentro del recuadro", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, "Luz uniforme y fondo limpio", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

        cv2.imshow('Captura de objetos', frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            # Capturar la región dentro del recuadro
            roi = aux_frame[y_start:y_start + recuadro_h, x_start:x_start + recuadro_w]
            roi_resized = cv2.resize(roi, (TARGET_IMAGE_SIZE, TARGET_IMAGE_SIZE))
            cv2.imwrite(os.path.join(ruta_carpeta, f'{nombre}_{count}.jpg'), roi_resized)
            print(f"Imagen {count} capturada.")
            count += 1

            if count >= num_imagenes:
                print("Se alcanzó la cantidad máxima de imágenes.")
                break

        elif key == ord('s'):
            print("Captura finalizada por usuario.")
            break

    cap.release()
    cv2.destroyAllWindows()

def iniciar_gui():
    def iniciar_captura():
        nombre = simpledialog.askstring("Nombre", "Ingrese el nombre del objeto:")
        if not nombre:
            messagebox.showerror("Error", "Debe ingresar un nombre.")
            return

        if nombre not in CLASS_FOLDERS:
            messagebox.showerror(
                "Error",
                f"Nombre no válido. Usa uno de estos: {', '.join(CLASS_FOLDERS)}",
            )
            return

        try:
            num_imagenes = simpledialog.askinteger("Cantidad", "Cantidad de imágenes a capturar (default: 300):", minvalue=1)
            if num_imagenes is None:
                num_imagenes = 300
        except ValueError:
            messagebox.showerror("Error", "Debe ingresar un número válido.")
            return

        messagebox.showinfo(
            "Iniciando captura",
            f"Iniciando captura de {num_imagenes} imágenes para {nombre}.",
        )
        capturar_datos(nombre, num_imagenes)

    root = tk.Tk()
    root.title("Captura de Objetos")
    root.geometry("400x300+500+30")
    root.resizable(False, False)

    label = tk.Label(root, text="Captura de Objetos", font=("Arial", 14))
    label.pack(pady=20)

    boton_iniciar = tk.Button(root, text="Iniciar Captura", font=("Arial", 12), command=iniciar_captura)
    boton_iniciar.pack(pady=10)

    boton_salir = tk.Button(root, text="Salir", font=("Arial", 12), command=root.destroy)
    boton_salir.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    iniciar_gui()
