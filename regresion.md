# Práctica de Regresión Lineal

El artículo más corto tiene 250 palabras y el más extenso 8401. Intentaremos ver con nuestra relación lineal si hay una correlación entre la cantidad de palabras del texto y la cantidad de Shares obtenidos. Filtramos los datos para incluir solo registros con menos de 3500 palabras y con menos de 80 000 compartidos. Graficaremos en azul los puntos con menos de 1808 palabras (la media) y en naranja los que tengan más de esas.

## Propósito: ¿Cuántas veces será compartido un artículo según cuántas palabras tenga?

### Datos a utilizar:

Eje X → Word count  
Eje Y → # Shares

### De la ecuación de la recta y = mX + b

Nuestra pendiente “m” es el coeficiente y el término independiente “b”.

![alt text](image-4.png)
![Recta de regresión](image-1.png)

## Conclusión:

- Coeficiente: Cada palabra extra suma aproximadamente 5.7 compartidos.
- Término independiente: Si el artículo tuviera 0 palabras, tendría unos 11 200 compartidos.
- Error cuadrático medio: 372 888 728 el modelo se equivoca bastante en sus predicciones.
- Puntaje de varianza: 0.06 el modelo solo explica el 6 % de los datos.

hay relación entre palabras y compartidos, pero el modelo **no predice muy bien**.

---

# Práctica de Regresión Lineal (Con más de una variable)

## Ecuación de la recta:

Y = b + m1 X1 + m2 X2 + … + m(n) X(n)

Variables:

- Cantidad de palabras
- Suma de 3 columnas:
  - La cantidad de enlaces
  - Comentarios
  - Cantidad de imágenes

## Resultados regresión múltiple

- Coeficientes calculados para las dos variables.
- Error cuadrático medio disminuye respecto a la regresión simple.
- Puntaje de varianza aumenta, mostrando un mejor ajuste.

## Visualización en 3D

![alt text](image-6.png)
![alt text](image-3.png)

## Conclusión general

### Regresión simple

- Coeficiente: 5.70
- Intercepto: 11,200
- Error cuadrático medio: 372,888,728
- Variance score (R²): 0.06
- Predicción para 2000 palabras: 22,595 shares

### Regresión múltiple

- Coeficientes: 6.63 palabras, -483.41 compartidos
- Intercepto: 16,922
- Error cuadrático medio: 352,122,816
- Variance score (R²): 0.11
- Predicción para 2000 palabras y suma=20: 20,518 shares

**¿mejoró?**

Si, la regresión múltiple tiene menor error y R² más alto con 0.11 , mientras la regresion simple con 0.06. Asi que el modelo múltiple es más útil.
