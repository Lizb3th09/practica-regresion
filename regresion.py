# -------------------------------
# PRACTICA REGRESION LINEAL
# -------------------------------

# Imports
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from sklearn import linear_model
from sklearn.metrics import mean_squared_error, r2_score

plt.rcParams['figure.figsize'] = (12, 8)
plt.style.use('ggplot')

# -------------------------------
# CARGAR DATOS
# -------------------------------
data = pd.read_csv("./articulos_ml.csv")
print("Dimensiones del dataset:", data.shape)
print(data.head())
print(data.describe())

# -------------------------------
# FILTRAR DATOS
# -------------------------------
filtered_data = data[(data['Word count'] <= 3500) & (data['# Shares'] <= 80000)]

# Colores según la media de palabras
colores = ['orange', 'blue']
asignar = ['orange' if w > 1808 else 'blue' for w in filtered_data['Word count']]

# Graficar dispersión
plt.scatter(filtered_data['Word count'], filtered_data['# Shares'], c=asignar, s=40)
plt.xlabel("Cantidad de Palabras")
plt.ylabel("Compartidos")
plt.title("Regresión Lineal Simple - Distribución de Shares")
plt.show()

# -------------------------------
# REGRESION LINEAL SIMPLE
# -------------------------------
X_train = filtered_data[["Word count"]].values
y_train = filtered_data['# Shares'].values

regr = linear_model.LinearRegression()
regr.fit(X_train, y_train)
y_pred = regr.predict(X_train)

print("\n--- Regresion Lineal Simple ---")
print('Coeficiente (pendiente):', regr.coef_[0])
print('Intercepto:', regr.intercept_)
print("Error cuadrático medio: %.2f" % mean_squared_error(y_train, y_pred))
print('Variance score: %.2f' % r2_score(y_train, y_pred))

# Predicción ejemplo
y_2000 = regr.predict([[2000]])
print("Predicción para 2000 palabras:", int(y_2000))

# -------------------------------
# REGRESION LINEAL MULTIPLE
# -------------------------------
# Crear variable suma: enlaces + comentarios + imágenes
suma = filtered_data["# of Links"] + filtered_data['# of comments'].fillna(0) + filtered_data['# Images video']
dataX2 = pd.DataFrame()
dataX2["Word count"] = filtered_data["Word count"]
dataX2["suma"] = suma
XY_train = dataX2.values
z_train = filtered_data['# Shares'].values

regr2 = linear_model.LinearRegression()
regr2.fit(XY_train, z_train)
z_pred = regr2.predict(XY_train)

print("\n--- Regresion Lineal Multiple ---")
print("Coeficientes:", regr2.coef_)
print("Intercepto:", regr2.intercept_)
print("Error cuadrático medio: %.2f" % mean_squared_error(z_train, z_pred))
print("Variance score: %.2f" % r2_score(z_train, z_pred))

# Predicción ejemplo
z_2000 = regr2.predict([[2000, 10+4+6]])
print("Predicción múltiple para 2000 palabras y suma=20:", int(z_2000))

# -------------------------------
# GRAFICA 3D REGRESION MULTIPLE
# -------------------------------
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Malla para el plano
xx, yy = np.meshgrid(np.linspace(0, 3500, 10), np.linspace(0, 60, 10))
zz = regr2.coef_[0]*xx + regr2.coef_[1]*yy + regr2.intercept_

# Plano de regresión
ax.plot_surface(xx, yy, zz, alpha=0.2, cmap='hot')

# Puntos reales
ax.scatter(XY_train[:,0], XY_train[:,1], z_train, c='blue', s=30)
# Puntos predichos
ax.scatter(XY_train[:,0], XY_train[:,1], z_pred, c='red', s=40)

# Etiquetas
ax.set_xlabel('Cantidad de Palabras')
ax.set_ylabel('Enlac+Coment+Imag')
ax.set_zlabel('compartidos')
ax.set_title('Regresion Lineal Multiple - 3D')

# Ajuste de la vista
ax.view_init(elev=30, azim=65)

plt.show()
