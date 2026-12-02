import os
import cv2
import numpy as np
import base64
from flask import Flask, render_template, request, jsonify

# Ruta base: carpeta 'computer_vision' (un nivel arriba de 'backend')
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

app = Flask(__name__, template_folder=FRONTEND_DIR)

# Usar el XML local en computer_vision/ (o cámbialo por cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cascade_path = os.path.join(BASE_DIR, 'haarcascade_frontalface_default.xml')
face_cascade = cv2.CascadeClassifier(cascade_path)

if face_cascade.empty():
    raise RuntimeError(f"Error al cargar el clasificador en cascada desde: {cascade_path}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detectar', methods=['POST'])
def detectar():
    data = request.json
    if not data or 'image' not in data:
        return jsonify({'error': 'No se recibió imagen'}), 400

    img_data = data['image'].split(',')[1]
    img_bytes = base64.b64decode(img_data)
    np_arr = np.frombuffer(img_bytes, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray_img,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(40, 40)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (255, 0, 0), 2)

    _, buffer = cv2.imencode('.jpg', image)
    img_base64 = base64.b64encode(buffer).decode('utf-8')

    return jsonify({
        'image': f'data:image/jpeg;base64,{img_base64}',
        'faces_count': len(faces)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)