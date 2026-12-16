# 3. Señales Elementales en Tiempo Discreto

Las señales elementales son secuencias básicas con definiciones matemáticas simples que sirven como **bloques de construcción** para representar y analizar señales más complejas.

---

### 1. Impulso Unitario (Delta de Kronecker) $\delta[n]$
Es un único pulso de amplitud $1$ ubicado exactamente en el origen $n = 0$, y $0$ en cualquier otro instante:

$$
\delta[n] = \begin{cases} 
1, & \text{para } n = 0 \\
0, & \text{para } n \neq 0
\end{cases}
$$

* **¿Para qué sirve?** Es la señal más importante para probar sistemas: al introducir $\delta[n]$ a un sistema, su salida es la **respuesta al impulso $h[n]$**, que caracteriza por completo al sistema.

---

### 2. Escalón Unitario $u[n]$
Permanece en $0$ para tiempos negativos y "se enciende" en $1$ a partir de $n = 0$ en adelante:

$$
u[n] = \begin{cases} 
1, & \text{para } n \ge 0 \\
0, & \text{para } n < 0
\end{cases}
$$

* **¿Para qué sirve?** Se usa para activar señales a partir de un instante específico (por ejemplo, $x[n]u[n]$ vuelve causal a una señal, eliminando sus valores para $n < 0$).

---

### 3. Rampa Unitaria $\Lambda[n]$ (o $r[n]$)
Crece linealmente con el índice $n$ a partir de $n = 0$:

$$
\Lambda[n] = \begin{cases} 
n, & \text{para } n \ge 0 \\
0, & \text{para } n < 0
\end{cases}
$$

---

### 4. Señal Exponencial $x[n] = a^n$ (o $e^{\alpha n}$)

#### A. Exponencial Real ($a \in \mathbb{R}$)
Su comportamiento depende directamente del valor de la base $a$:
* **$a > 1$:** Crece exponencialmente hacia $+\infty$.
* **$0 < a < 1$:** Decae exponencialmente hacia $0$.
* **$-1 < a < 0$:** Decae hacia $0$ alternando signo ($+, -, +, -$).
* **$a < -1$:** Crece sin límite alternando signo.

#### B. Exponencial Compleja ($x[n] = e^{j\omega_0 n}$)
Por la **fórmula de Euler**, una exponencial compleja representa una oscilación en el plano complejo con parte real (coseno) y parte imaginaria (seno):

$$e^{j\omega_0 n} = \cos(\omega_0 n) + j\sin(\omega_0 n)$$

* **Regla clave:** A diferencia del tiempo continuo, en tiempo discreto una exponencial compleja es **periódica** únicamente si su frecuencia angular $\omega_0$ es un múltiplo racional de $2\pi$ ($\frac{\omega_0}{2\pi} = \frac{k}{N}$).

---

### Laboratorio Interactivo en Python

El script `senales_elementales.py` permite visualizar estas señales, modificar parámetros como el factor de decaimiento $a$ o la frecuencia $\omega_0$, y observar en tiempo real la diferencia entre parte real e imaginaria en la exponencial compleja.
