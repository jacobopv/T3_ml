import joblib
from pathlib import Path 
import numpy as np 
import matplotlib.pyplot as plt 
from sklearn.linear_model import LinearRegression 

# Predecir los precios de viviendas segun la superficie en m2

# Datos de entrenamiento X y Y

x = np.array([[70], [80], [90], [100], [110], [120], [130], [140], [150]]) # metros cuadrados de superficie 

y = np.array([420000000, 800000000, 900080000, 1500088880, 1888888880, 2100000000, 2400000000, 2700000000, 3000000000]) #precios en pesos colombianos

# Entrenar el modelo de regresion lineal
model = LinearRegression()
model.fit(x,y)

#  # Predicciones de prueba
# y_pred = model.predict(x)

# # imprimir los coeficientes del modelo
# print("Coeficiente de regresion", model.coef_[0])
# print("Termino independiente", model.intercept_)

# # Graficar datos reales 
# plt.scatter(x,y, color ='red', label='Datos reales')

# # Graficar la linea de regresion 
# plt.plot(x,y_pred, color ='blue', label= 'Linea de regresion')

# # Agregar etiquetas y titulo
# plt.xlabel('Superficie (m2)')
# plt.ylabel('Precio (COP)')
# plt.title('Regresion lineal: Precio de viviendas segun la super')
# plt.legend()
# plt.grid(True)

# # Mostrar la grafica 
# plt.show()

# Guardar(Serializar) el moodelo entrenado en un archivo
BASE_DIR = Path(__file__).resolve().parent 
MODEL_PATH = BASE_DIR / "model/linear_model.joblib"

joblib.dump(model, MODEL_PATH)