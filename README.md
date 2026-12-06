# Proyecto intermedio: proceso de Ornstein-Uhlenbeck y reversión a la media

## Qué es

Modelo de una partícula browniana atrapada en un potencial armónico
V(x) = 1/2*k*x², sumergida en un baño térmico a temperatura T con coeficiente
de fricción γ, en el régimen sobreamortiguado. Es el proceso físico canónico
con reversión a la media y la base del modelo de Vasicek para tasas de
interés en finanzas cuantitativas.

## Pregunta que responde

¿Cómo dependen el tiempo de relajación τ y la varianza estacionaria σ² del
proceso de Ornstein-Uhlenbeck de la rigidez k, la fricción γ y la temperatura
T? ¿Qué implica esto para la reversión a la media en precios de activos?

## Cómo correrlo

1. Clonar el repositorio.
2. `pip install -r requirements.txt`
3. Abrir `01-planteamiento.ipynb`, `02-solucion.ipynb` y `03-graficas.ipynb`
   en orden, cada uno con **Kernel → Restart Kernel and Run All Cells**.

Cada notebook importa `modelo.py` y corre independientemente.

## Estructura

- `modelo.py` — símbolos, parámetros y funciones del modelo (sin `display`).
- `01-planteamiento.ipynb` — sistema físico, reducción a O-U y pregunta concreta.
- `02-solucion.ipynb` — solución analítica de media y varianza, verificación
  de equipartición y cálculo de τ y t₁/₂.
- `03-graficas.ipynb` — simulación numérica (Euler-Maruyama), convergencia de
  la varianza y comparación con la distribución de Boltzmann.
