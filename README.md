<div align="center">

# T3 Machine Learning

**Cuatro proyectos de aprendizaje automático, desplegados y listos para probar.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

[**Computer Vision**](https://t3ml-frontend.vercel.app/) ·
[**Random Forest**](https://randomforestjacobopaniagua.streamlit.app/) ·
[**Regresión lineal**](https://t3ml-jacobopaniagua.up.railway.app/)

</div>

> Proyecto del trimestre 3 de **Análisis y Desarrollo de Software**. Reúne un detector de rostros con cámara, un clasificador de diagnósticos, un tasador de viviendas y un chatbot de Telegram.

## Navegación

- [Chatbot](#chatbot)
- [Computer Vision](#computer-vision)
- [Despliegues](#despliegues)
- [Ejecutar Random Forest localmente](#ejecutar-random-forest-localmente)
- [Random Forest](#random-forest)
- [Regresión lineal](#regresión-lineal)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Autor](#autor)

## Chatbot

Bot básico para Telegram hecho con `pyTelegramBotAPI`. Responde a `/start` y `/help` con un saludo y repite cualquier otro mensaje de texto.

| | |
|---|---|
| **Tecnología** | Python, pyTelegramBotAPI |
| **Ejecución** | Local, el proceso debe mantenerse activo |
| **Bot** | [@TU_BOT](https://t.me/TU_BOT) |

Para ejecutarlo, crea `ml_models/chatbot/.env` con el token que entrega BotFather (hay un ejemplo en `.env.example`):

```powershell
cd ml_models/chatbot
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python bot.py
```

> [!WARNING]
> El token del bot es una credencial. No lo escribas en el código ni subas el archivo `.env` al repositorio.

## Computer Vision

Detecta rostros en vivo desde la cámara del navegador. La interfaz captura cada fotograma y lo envía al servidor, que usa OpenCV con un clasificador Haar en cascada, dibuja un recuadro sobre cada rostro y devuelve la imagen procesada junto con el número de rostros detectados.

| | |
|---|---|
| **Aplicación** | [t3ml-frontend.vercel.app](https://t3ml-frontend.vercel.app/) |
| **API** | [Estado](https://t3-ml-7zxt.onrender.com/health) |
| **Tecnología** | Flask, OpenCV, HTML y JavaScript |
| **Plataformas** | Vercel (interfaz) y Render (API) |

> [!NOTE]
> La API corre en el plan gratuito de Render, que se suspende por inactividad. La primera petición puede tardar cerca de un minuto en responder.

<details>
<summary>Ejecutar localmente</summary>

```powershell
# Terminal 1: API
cd ml_models/computer_vision/backend
pip install -r requirements.txt
python app.py

# Terminal 2: interfaz
cd ml_models/computer_vision/frontend
python -m http.server 8080
```

Abre [http://localhost:8080](http://localhost:8080). Desde `localhost`, la interfaz usa automáticamente la API local en el puerto 5000. El notebook `main.ipynb` conserva el prototipo inicial.

</details>

## Despliegues

| Proyecto | Plataforma | Enlace |
|---|---|---|
| Chatbot de Telegram | Ejecución local | Requiere mantener el proceso activo |
| Computer Vision, API | Render | [Estado `/health`](https://t3-ml-7zxt.onrender.com/health) |
| Computer Vision, interfaz | Vercel | [Abrir aplicación](https://t3ml-frontend.vercel.app/) |
| Random Forest | Streamlit Community Cloud | [Abrir aplicación](https://randomforestjacobopaniagua.streamlit.app/) |
| Regresión lineal, API | Railway | [Documentación `/docs`](https://t3mldocs-jacobopaniagua.up.railway.app/docs) |
| Regresión lineal, interfaz | Railway | [Abrir aplicación](https://t3ml-jacobopaniagua.up.railway.app/) |

## Ejecutar Random Forest localmente

Desde la raíz del repositorio, en PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r ml_models/random_forest/requirements.txt
python ml_models/random_forest/1.Crear_dataset.py
python ml_models/random_forest/2.Entrenar_modelo.py
streamlit run ml_models/random_forest/3.Predecir_enfermedad.py
```

La aplicación queda en [http://localhost:8501](http://localhost:8501). Para detener el servidor, pulsa `Ctrl+C`.

## Random Forest

Clasificador interactivo hecho con Streamlit. Recibe 34 variables clínicas (signos vitales, factores de riesgo y síntomas) y calcula la probabilidad de cinco diagnósticos: infarto, neumonía, gripe, ansiedad y gastroenteritis.

| | |
|---|---|
| **Aplicación** | [randomforestjacobopaniagua.streamlit.app](https://randomforestjacobopaniagua.streamlit.app/) |
| **Modelo** | `RandomForestClassifier` de 200 árboles |
| **Datos** | 5.000 registros sintéticos, 70 % entrenamiento y 30 % prueba |
| **Tecnología** | Streamlit, scikit-learn, pandas, Plotly |

<details>
<summary>Flujo de generación y entrenamiento</summary>

1. `1.Crear_dataset.py` genera `data/dataset_medico_ampliado.csv`.
2. `2.Entrenar_modelo.py` evalúa el modelo y guarda `models/modelo_random_forest_ampliado.pkl`.
3. `3.Predecir_enfermedad.py` carga el modelo y muestra el formulario interactivo.

</details>

> [!IMPORTANT]
> Los datos son sintéticos y sirven para demostrar el flujo técnico. No es una herramienta clínica ni sustituye la evaluación de un profesional de salud.

## Regresión lineal

Tasador de viviendas dividido en dos servicios: una interfaz Django con el formulario y una API FastAPI que ejecuta el modelo. Recibe el área en metros cuadrados y devuelve un valor estimado en pesos colombianos (COP).

| | |
|---|---|
| **Aplicación** | [t3ml-jacobopaniagua.up.railway.app](https://t3ml-jacobopaniagua.up.railway.app/) |
| **API** | [Documentación](https://t3mldocs-jacobopaniagua.up.railway.app/docs) |
| **Modelo** | `LinearRegression` de scikit-learn, entrenado con área en m² |
| **Tecnología** | Django, FastAPI, scikit-learn |
| **Plataforma** | Railway |

<details>
<summary>Ejemplo de petición a la API</summary>

```bash
curl -X POST https://t3mldocs-jacobopaniagua.up.railway.app/predict \
  -H "Content-Type: application/json" \
  -d '{"area_m2": 85.5}'
```

También acepta `GET`, por ejemplo `/predict?area_m2=85.5`.

</details>

<details>
<summary>Ejecutar localmente</summary>

```powershell
# Terminal 1: API
cd ml_models/linear_regression/backend
pip install -r requirements.txt
python train.py
uvicorn main:app --reload --port 8000

# Terminal 2: interfaz
cd ml_models/linear_regression/frontend
pip install -r requirements.txt
python manage.py runserver 8001
```

Abre [http://localhost:8001](http://localhost:8001). La interfaz usa por defecto la API en `http://127.0.0.1:8000`.

</details>

> [!NOTE]
> El valor es una estimación y no reemplaza un avalúo profesional.

## Estructura del repositorio

```text
.
├── data_load/                         # Notebooks para cargar datos
│   └── data/                          # Excel, CSV y resultados de web scraping
├── ml_models/
│   ├── chatbot/                       # Chatbot de Telegram
│   ├── computer_vision/
│   │   ├── backend/                   # API con Flask y OpenCV (Render)
│   │   ├── frontend/                  # Interfaz web (Vercel)
│   │   └── main.ipynb                 # Prototipo en notebook
│   ├── linear_regression/
│   │   ├── backend/                   # API con FastAPI y modelo (Railway)
│   │   └── frontend/                  # Interfaz con Django (Railway)
│   └── random_forest/                 # Dataset, entrenamiento y app (Streamlit)
│       ├── data/
│       ├── models/
│       ├── 1.Crear_dataset.py
│       ├── 2.Entrenar_modelo.py
│       └── 3.Predecir_enfermedad.py
└── README.md
```

## Autor

**Jacobo Paniagua Valencia**
Ficha: 3494620
Análisis y Desarrollo de Software, SENA
