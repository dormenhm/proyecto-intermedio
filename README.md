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

## Resultados y conclusiones

-Media : ⟨x(t)⟩=x_0 e^{-theta t}, con theta = k/gamma.
-Varianza: Var(x(t))=(D/theta)(1-e^{-2 theta t}), con D = k_B T/gamma.
-Varianza estacionaria: sigma^2 = k_BT/k. **Donde no depende de gamma.**
-Tiempo de relajación: tau = gamma/k. **No depende de T**.
-Vida media: t_{1/2}=tau ln(2)=(gamma/k) ln(2).

Interpretación:

- La fricción solo fija la escala temporal (qué tan rápido se alcanza el
  equilibrio); la temperatura y la rigidez fijan la amplitud del equilibrio.
- La varianza estacionaria satisface el teorema de equipartición: 1/2 k ⟨x²⟩ = 1/2k_B T, donde verificamos en el notebook 02.
- En el modelo de Vasicek, la velocidad de reversión y la volatilidad del
  activo son parámetros independientes del nivel medio de largo plazo.
  Este resultado reproduce esa independencia desde la física.

**Advertencia:** es un modelo de juguete con motivación financiera. Los
precios de activos reales no son O-U: no tienen un nivel de equilibrio
físico y son positivos (mejor descritos por movimiento browniano geométrico).
El valor del modelo es pedagógico y su uso real es en *pairs trading* y
tasas de interés, no en la predicción de precios.

