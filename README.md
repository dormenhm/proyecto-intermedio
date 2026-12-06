# Proyecto intermedio: proceso de Ornstein-Uhlenbeck y reversión a la media

## Qué es

Modelo de una partícula browniana atrapada en un potencial armónico
V(x) = ½ k x², sumergida en un baño térmico a temperatura T con coeficiente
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

- Media: ⟨x(t)⟩ = x₀ e^{-θt}, con θ = k/γ.
- Varianza: Var(x(t)) = (D/θ)(1 − e^{−2θt}), con D = k_B T/γ.
- Varianza estacionaria: σ² = k_B T / k. **No depende de γ.**
- Tiempo de relajación: τ = γ / k. **No depende de T.**
- Vida media: t₁/₂ = τ ln 2 = (γ/k) ln 2.

Interpretación:

- La fricción solo fija la escala temporal (qué tan rápido se alcanza el
  equilibrio); la temperatura y la rigidez fijan la amplitud del equilibrio.
- La varianza estacionaria satisface el teorema de equipartición:
  ½ k ⟨x²⟩ = ½ k_B T, verificado simbólicamente en `02-solucion.ipynb`.
- En el modelo de Vasicek, la velocidad de reversión y la volatilidad del
  activo son parámetros independientes del nivel medio de largo plazo.
  Este resultado reproduce esa independencia desde la física.

**Advertencia:** es un modelo de juguete con motivación financiera. Los
precios de activos reales no son O-U: no tienen un nivel de equilibrio
físico y son positivos (mejor descritos por movimiento browniano geométrico).
El valor del modelo es pedagógico y su uso real es en *pairs trading* y
tasas de interés, no en la predicción de precios.