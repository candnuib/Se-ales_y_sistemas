# 4. Clasificación de Señales en Tiempo Discreto

Una misma secuencia $x[n]$ puede clasificarse según su comportamiento energético, su repetición en el tiempo o su simetría respecto al origen ($n = 0$).

---

## 1. Señales de Energía vs. Señales de Potencia

Para medir qué tan "grande" es una señal discreta a lo largo del tiempo, se definen su **energía total** y su **potencia promedio**:

* **Energía total en $[-N, N]$:**
  $$E_N = \sum_{n=-N}^{N} |x[n]|^2, \qquad E_\infty = \lim_{N \to \infty} \sum_{n=-N}^{N} |x[n]|^2$$

* **Potencia promedio en $[-N, N]$:**
  $$P_N = \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2, \qquad P_\infty = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2$$

### Reglas de clasificación
* **Señal de energía:** Tiene energía finita ($0 < E_\infty < \infty$). Como se concentra o se desvanece con el tiempo, su potencia promedio es $P_\infty = 0$. *(Ejemplo: una secuencia finita o una exponencial decreciente con $|a| < 1$ para $n \ge 0$).*
* **Señal de potencia:** Tiene potencia promedio finita y distinta de cero ($0 < P_\infty < \infty$). Al mantenerse activa indefinidamente, su energía total es $E_\infty = \infty$. *(Ejemplo: una señal periódica o una constante).*
* **Ni de energía ni de potencia:** Ni $E_\infty$ ni $P_\infty$ son finitas (ambas divergen a $\infty$). *(Ejemplo: una rampa o una exponencial creciente con $|a| > 1$).*

> **Tip rápido:** Toda señal de energía tiene potencia $0$, y toda señal de potencia tiene energía $\infty$, pero no toda señal infinita es de potencia.

---

## 2. Señales Periódicas vs. Aperiódicas

* **Señal periódica:** Una secuencia $x[n]$ es periódica si existe un entero positivo $N > 0$ (llamado **período fundamental**) tal que se repite exactamente cada $N$ muestras:
  $$x[n + N] = x[n] \quad \text{para todo } n$$
  Si no existe ningún entero $N > 0$ que cumpla esto, la señal es **aperiódica**.

### Regla importante en tiempo discreto
En señales senoidales o exponenciales complejas del tipo $\cos(\omega_0 n)$ o $e^{j\omega_0 n}$, **no basta con que $\omega_0$ exista**: para que la secuencia discreta sea periódica, el período en muestras $N$ debe ser un **número entero**. Esto ocurre si y solo si:
$$\frac{2\pi}{\omega_0} = \frac{N}{k} \quad \text{con } k, N \in \mathbb{Z}^+$$
(es decir, $\frac{\omega_0}{2\pi}$ debe ser un número racional).

---

## 3. Señales Pares vs. Impares

Esta clasificación analiza la simetría de la señal al invertir el eje del tiempo ($n \to -n$):

* **Señal par:** Es simétrica respecto al eje vertical ($n = 0$):
  $$x[-n] = x[n] \quad \text{para todo } n$$
  *(Ejemplo: $\cos(\omega_0 n)$).*

* **Señal impar:** Es antisimétrica respecto al origen; al reflejarla en $n$, cambia de signo:
  $$x[-n] = -x[n] \quad \text{para todo } n$$
  *(Nota: si es impar y está definida en $n = 0$, siempre cumple $x[0] = 0$).*

### Descomposición par e impar
Cualquier señal discreta $x[n]$ puede escribirse como la suma de una parte par $x_p[n]$ y una parte impar $x_i[n]$:
$$x[n] = x_p[n] + x_i[n]$$
donde:
$$x_p[n] = \frac{1}{2}\Big(x[n] + x[-n]\Big), \qquad x_i[n] = \frac{1}{2}\Big(x[n] - x[-n]\Big)$$
