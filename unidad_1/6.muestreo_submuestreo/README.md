# 6. Muestreo, Submuestreo (Downsampling), Nyquist-Shannon y Aliasing

Cuando pasamos de una señal en tiempo continuo a una en tiempo discreto o reducimos su tasa de muestreo, aparecen dos conceptos clave: el **período/frecuencia de muestreo** y el **límite de Nyquist** para evitar distorsión por *aliasing*.

---

## 1. Período de Muestreo ($T_s$) y Frecuencia de Muestreo ($f_s$)

- **Período de muestreo ($T_s$):** Tiempo transcurrido entre una muestra y la siguiente (en segundos, $s$).
- **Frecuencia de muestreo ($f_s$):** Número de muestras tomadas por segundo (en hertz, $\text{Hz}$):

$$f_s = \frac{1}{T_s}, \qquad T_s = \frac{1}{f_s}$$

Si el período se duplica ($2T_s$, o "$\frac{1}{2t}$" si pensamos en una tasa reducida a la mitad respecto a un intervalo base), tomamos la mitad de muestras por unidad de tiempo, es decir, reducimos la tasa efectiva de muestreo.

---

## 2. Submuestreo (*Downsampling*) y Escalado Temporal

- **Escalado temporal en secuencias:** Al evaluar $x[\mu n]$ (por ejemplo con $\mu = 2$, $x[2n]$), se toma una muestra cada $\mu$ pasos del índice original, comprimiendo o "saltando" muestras en la secuencia discreta.
- **Submuestreo (*downsampling*):** Consiste en reducir la tasa de muestreo (por ejemplo, conservar 1 de cada $M$ muestras, reduciendo la frecuencia efectiva a $f_s / M$). Si se reduce sin filtrar previamente las altas frecuencias, las componentes por encima del nuevo límite de Nyquist generan **aliasing**.

---

## 3. Teorema de Muestreo de Nyquist–Shannon y Aliasing

Para poder reconstruir sin pérdida una señal continua de ancho de banda $BW$ (o frecuencia máxima $f_{\max}$), la frecuencia de muestreo $f_s$ debe cumplir el **criterio de Nyquist**:

$$f_s > 2 \cdot f_{\max} \quad (\text{o } f_s > 2 \cdot BW)$$

La **frecuencia de Nyquist** es:

$$f_N = \frac{f_s}{2}$$

### ¿Qué pasa si $f > BW$ (o $f > f_s/2$)?
Si la frecuencia de la señal supera el límite permitido para la tasa de muestreo actual, las muestras no alcanzan a describir la oscilación real y la señal **se pliega o disfraza como otra frecuencia menor** dentro de la banda $[0, f_s/2]$: a esto se le llama **aliasing**.

- En un sistema con *timer* periódico, la frecuencia de actualización/muestreo queda fijada por la interrupción del temporizador.
- Si la frecuencia de la señal excede el límite de Nyquist asociado a esa tasa, la forma de onda reconstruida o observada mostrará un tono o ritmo aparente distinto (frecuencia aliada) y pérdida de fidelidad.

---

## 4. Práctica de Laboratorio: ESP32 + DAC de 10 Bits con Timers

En la práctica de laboratorio se trabajó con un **ESP32**, un **DAC de 10 bits** y **timers** para generar/leer señales a intervalos temporizados:

- **Resolución de 10 bits:** Un convertidor digital-analógico (DAC) de $10\text{ bits}$ dispone de $2^{10} = 1024$ niveles discretos de cuantización (códigos de $0$ a $1023$). El paso mínimo de voltaje depende del voltaje de referencia $V_{\text{ref}}$:

$$\Delta V = \frac{V_{\text{ref}}}{2^{10}} = \frac{V_{\text{ref}}}{1024}$$

- **Control por *timers*:** Usar *timers* por hardware permite mantener un período $T_s$ estable y preciso sin depender de retardos bloqueantes (`delay`) ni de la carga variable del bucle principal.
- **Observación de *aliasing*:** Al aumentar la frecuencia $f$ de la señal por encima del ancho de banda / límite impuesto por la tasa de muestreo ($f > BW$ o $f > f_s/2$), se hace evidente el **aliasing** en la señal resultante.

---

## 5. Programas de Apoyo en Python

1. **`Graficar_submuestreo.py`:** Útil para probar transformaciones de índices en secuencias discretas (reflexión, escalado temporal $\mu$ y desplazamiento $k$) con extensión por puntos[cite: 4].
2. **`practica_muestreo_aliasing.py`:** Enfocado en explorar $f_s$, $T_s$, comparación de la señal continua vs. muestreada, aparición de **aliasing** cuando $f > f_s/2$ y el escalonamiento en **10 bits** ($0\text{–}1023$).
