"""Modelo del proceso de Ornstein-Uhlenbeck.

Partícula browniana sobreamortiguada en un potencial armónico V(x) = ½ k x²,
sumergida en un baño térmico a temperatura T con coeficiente de fricción γ.

Ecuación de Langevin sobreamortiguada:
    γ dx/dt = -k x + ξ(t)
con ⟨ξ(t)ξ(t')⟩ = 2 γ k_B T δ(t - t').

Reescrita como proceso de O-U:
    dx/dt = -θ x + η(t),   θ = k/γ,   D = k_B T/γ,
con ⟨η(t)η(t')⟩ = 2 D δ(t - t').
"""

import sympy as sp

# ---------------------------------------------------------------------------
# Símbolos con suposiciones
# ---------------------------------------------------------------------------
t = sp.symbols('t', positive=True, real=True)          # tiempo
x0 = sp.symbols('x_0', real=True)                      # posición inicial

k = sp.symbols('k', positive=True, real=True)          # rigidez [N/m]
gamma = sp.symbols('gamma', positive=True, real=True)  # fricción [kg/s]
T = sp.symbols('T', positive=True, real=True)          # temperatura [K]
k_B = sp.symbols('k_B', positive=True, real=True)      # Boltzmann [J/K]

theta = sp.symbols('theta', positive=True, real=True)  # tasa de relajación [1/s]
D = sp.symbols('D', positive=True, real=True)          # coef. difusión [m²/s]


# ---------------------------------------------------------------------------
# Relaciones entre parámetros físicos y parámetros del proceso
# ---------------------------------------------------------------------------
def theta_en_parametros():
    """θ = k / γ."""
    return k / gamma


def D_en_parametros():
    """Coeficiente de difusión de Einstein: D = k_B T / γ."""
    return k_B * T / gamma


# ---------------------------------------------------------------------------
# Ecuaciones diferenciales
# ---------------------------------------------------------------------------
def ecuacion_media():
    """EDO para la media: d⟨x⟩/dt = -θ ⟨x⟩."""
    X = sp.Function('X')
    return sp.Eq(X(t).diff(t), -theta * X(t))


def ecuacion_varianza():
    """EDO para la varianza: dVar/dt = -2 θ Var + 2 D."""
    V = sp.Function('V')
    return sp.Eq(V(t).diff(t), -2 * theta * V(t) + 2 * D)


# ---------------------------------------------------------------------------
# Soluciones
# ---------------------------------------------------------------------------
def solucion_media():
    """⟨x(t)⟩ con ⟨x(0)⟩ = x₀."""
    X = sp.Function('X')
    sol = sp.dsolve(ecuacion_media(), X(t), ics={X(0): x0})
    return sp.simplify(sol.rhs)


def solucion_varianza():
    """Var(x(t)) con Var(0) = 0 (partícula en x₀ determinista)."""
    V = sp.Function('V')
    sol = sp.dsolve(ecuacion_varianza(), V(t), ics={V(0): 0})
    return sp.simplify(sol.rhs)


def varianza_estacionaria():
    """Límite t → ∞ de la varianza, en parámetros θ y D."""
    return sp.simplify(sp.limit(solucion_varianza(), t, sp.oo))


# ---------------------------------------------------------------------------
# Versiones en parámetros físicos (k, γ, T)
# ---------------------------------------------------------------------------
def _subs_fisicas(expr):
    return sp.simplify(expr.subs({theta: theta_en_parametros(),
                                  D: D_en_parametros()}))


def solucion_media_fisica():
    return _subs_fisicas(solucion_media())


def solucion_varianza_fisica():
    return _subs_fisicas(solucion_varianza())


def varianza_estacionaria_fisica():
    return _subs_fisicas(varianza_estacionaria())


# ---------------------------------------------------------------------------
# Escalas de tiempo
# ---------------------------------------------------------------------------
def tiempo_relajacion():
    """τ = 1 / θ."""
    return 1 / theta


def vida_media():
    """t₁/₂ = τ · ln 2."""
    return sp.log(2) / theta


def tiempo_relajacion_fisico():
    return _subs_fisicas(tiempo_relajacion())


def vida_media_fisica():
    return _subs_fisicas(vida_media())


# ---------------------------------------------------------------------------
# Parámetros numéricos de ejemplo (exactos, en forma racional)
# ---------------------------------------------------------------------------
# Se usan en el notebook de gráficas. La conversión a float se hace allá,
# porque el README solo permite flotantes en la parte numérica de las gráficas.
par = {
    'k':     sp.Rational(1),
    'gamma': sp.Rational(2),
    'T':     sp.Rational(1),
    'k_B':   sp.Rational(1),
}
par['theta'] = par['k'] / par['gamma']                    # 1/2
par['D']     = par['k_B'] * par['T'] / par['gamma']       # 1/2