import os
import base64

import cv2
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

# El XML ahora vive DENTRO de la carpeta backend (Render solo despliega esa carpeta)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CASCADE_PATH = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")

face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
if face_cascade.empty():
    raise RuntimeError(f"Error al cargar el clasificador en cascada desde: {CASCADE_PATH}")

app = Flask(__name__)
# El frontend vive en otro dominio (Vercel), por eso se habilita CORS
CORS(app)


@app.route("/")
def inicio():
    return jsonify({"mensaje": "API de deteccion de rostros activa", "endpoint": "/detectar"})


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/detectar", methods=["POST"])
def detectar():
    data = request.get_json(silent=True)
    if not data or "image" not in data:
        return jsonify({"error": "No se recibio imagen"}), 400

    try:
        img_data = data["image"].split(",")[1]
        img_bytes = base64.b64decode(img_data)
        np_arr = np.frombuffer(img_bytes, np.uint8)
        image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
        if image is None:
            return jsonify({"error": "No se pudo leer la imagen"}), 400
    except Exception:
        return jsonify({"error": "Imagen invalida"}), 400

    gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray_img,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(40, 40),
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

    _, buffer = cv2.imencode(".jpg", image)
    img_base64 = base64.b64encode(buffer).decode("utf-8")

    return jsonify({
        "image": f"data:image/jpeg;base64,{img_base64}",
        "faces_count": len(faces),
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)