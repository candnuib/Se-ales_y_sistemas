# 1. Procesamiento Digital de Señales (PDS)

También conocido como:
- Señales y sistemas
- Tratamiento digital de señales
- *Signal processing*

## Panorama general: Entrada $x(t)$, sistema $h(t)$ y salida $y(t)$

En el estudio de señales y sistemas se analiza cómo una entrada se transforma al pasar por algo que la modifica:

- **Entrada $x(t)$:** puede entenderse como:
  - Señal
  - Fuente
  - Función
  - Serie de tiempo
  - Archivo

- **Sistema $h(t)$:** es aquello que procesa o transforma la señal de entrada y puede representarse como:
  - Sistema
  - Dispositivo
  - Circuito
  - Modelo matemático
  - Función de transferencia
  - Algoritmo

- **Salida $y(t)$:** es el resultado obtenido después de que $x(t)$ pasa por $h(t)$.

```text
[ x(t) ] ---> ( h(t) ) ---> [ y(t) ]
```

## ¿Qué es una señal en tiempo continuo?

Es una señal o función cualquiera $f(t)$ (o $x(t)$) definida con respecto al tiempo $t$ para todo valor real, teóricamente en el intervalo $-\infty \le t \le \infty$. En una computadora se aproxima usando incrementos de tiempo muy pequeños.

## Señal en tiempo discreto y muestreo

El **muestreo** (*sampling*) consiste en tomar valores de una señal en tiempo continuo $x(t)$ en instantes específicos separados por un período de muestreo $T_s$ (pulsos de tiempo), obteniendo una secuencia en tiempo discreto $x[n] = x(nT_s)$ para $n \in \mathbb{Z}$.

```text
x(t) --[ Muestreo cada Ts ]--> x[n] --[ Sistema / Procesamiento ]--> y[n]
```

## Código práctico en Python

```python
import matplotlib.pyplot as plt
import numpy as np

# 1. Parámetros de muestreo y tiempo
ts = 0.05  # Período de muestreo Ts (en segundos) -> fs = 20 Hz
t_start, t_end = 0.0, 2.0  # Intervalo de tiempo a graficar

# Tiempo "continuo" (alta resolución) y tiempo discreto n * Ts
dt = ts / 50  # Paso muy pequeño para aproximar tiempo continuo
t_cont = np.arange(t_start, t_end + dt, dt)

n = np.arange(int(t_start / ts), int(t_end / ts) + 1)
t_disc = n * ts


# 2. Señal aleatoria en tiempo continuo x(t) generada al iniciar
rng = np.random.default_rng()  # Semilla aleatoria distinta en cada ejecución
f1 = rng.uniform(1.0, 4.0)  # Frecuencia 1 (Hz)
f2 = rng.uniform(4.5, 8.0)  # Frecuencia 2 (Hz)
a1 = rng.uniform(0.5, 1.5)  # Amplitud 1
a2 = rng.uniform(0.3, 1.0)  # Amplitud 2
phi1 = rng.uniform(0, 2 * np.pi)
phi2 = rng.uniform(0, 2 * np.pi)


def x_continua(t):
    return a1 * np.sin(2 * np.pi * f1 * t + phi1) + a2 * np.cos(
        2 * np.pi * f2 * t + phi2
    )


x_t = x_continua(t_cont)
x_n = x_continua(t_disc)  # Muestreo ideal: x[n] = x(n * Ts)

# 3. Gráfica comparativa
plt.figure(figsize=(10, 5))
plt.plot(t_cont, x_t, label="Señal continua $x(t)$", linewidth=1.8)
markerline, stemlines, baseline = plt.stem(
    t_disc,
    x_n,
    linefmt="C1-",
    markerfmt="C1o",
    basefmt="k-",
    label=f"Señal muestreada $x[n] = x(nT_s)$, $T_s = {ts}$ s",
)
plt.setp(stemlines, linewidth=1.1, alpha=0.8)
plt.setp(markerline, markersize=5)

plt.title("Comparación: Señal en Tiempo Continuo vs. Muestreo en Tiempo Discreto ($T_s$)")
plt.xlabel("Tiempo $t$ [s]")
plt.ylabel("Amplitud")
plt.xlim(t_start, t_end)
plt.grid(True, linestyle="--", alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()
```

## Referencia y recomendaciones

- **Referencia:** John G. Proakis y Dimitris G. Manolakis, *Tratamiento digital de señales* (*Digital Signal Processing*).
- **Recomendaciones para empezar:**
  - Relaciona siempre la notación matemática ($x(t)$, $x[n]$, $h(t)$, $y(t)$) con casos físicos o de código (sensores, audio, filtros, arreglos en Python/NumPy).
  - Modifica `ts` y los rangos de frecuencia en el código para observar cómo cambia la representación discreta respecto a la curva continua.
  - Refuerza primero la intuición visual y temporal antes de pasar a transformadas y análisis de frecuencia.
