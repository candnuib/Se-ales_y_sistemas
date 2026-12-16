# 2. Formas de Representar una Señal en Tiempo Discreto

Una vez que muestreamos una señal continua $x(t)$ cada $T_s$ segundos, obtenemos una secuencia de números $x[n]$ indexada por el número entero n. Existen **cuatro formas equivalentes** de representar esta misma señal.

Para entenderlas, usaremos como ejemplo una señal que vale `1` en $n=1$, `4` en $n=2$, `1` en $n=3$ y `0` en cualquier otro instante.

---

### 1. Representación Gráfica
Consiste en dibujar cada muestra como una línea vertical con un punto en la cima (*gráfica de tallo o stem*) sobre el eje horizontal de índices enteros n. Entre un entero y otro **no existe señal** (es indefinida, no vale cero).

<img width="885" height="436" alt="image" src="https://github.com/user-attachments/assets/cabd4ba8-707d-40fa-9942-ce4f41ae49c0" />

### 2. Representación Funcional
Describe la señal mediante una llave matemática indicando qué valor toma $x(n)$ para cada índice o conjunto de índices $n$:

$$
x(n) = \begin{cases} 
1, & \text{para } n = 1, 3 \\
4, & \text{para } n = 2 \\
0, & \text{en otro caso}
\end{cases}
$$

### 3. Representación Tabular
Organiza los índices $n$ en la fila superior y los valores correspondientes de amplitud $x(n)$ en la fila inferior:

| $n$ | $\dots$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $\dots$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$x(n)$** | $\dots$ | $0$ | $0$ | $0$ | $1$ | $4$ | $1$ | $0$ | $0$ | $\dots$ |

### 4. Representación como Secuencia
Es la forma más compacta y utilizada en libros y programación. Se escriben los valores entre llaves separados por comas:

$$x(n) = \{ \dots, 0, \underset{\uparrow}{0}, 1, 4, 1, 0, 0, \dots \}$$

#### Reglas clave para leer una secuencia:
1. **La flecha ($\uparrow$) marca el origen ($n = 0$):** Indica cuál muestra corresponde al instante $n = 0$. Los elementos a su izquierda tienen índices negativos ($n = -1, -2, \dots$) y los de la derecha índices positivos ($n = 1, 2, \dots$).
2. **¿Qué pasa si NO hay flecha?** Por convención estándar, si no se coloca ninguna flecha, se asume automáticamente que **el primer valor escrito corresponde a $n = 0$**.
   - Por ejemplo: $x(n) = \{1, 4, 1\}$ significa que $x(0)=1$, $x(1)=4$ y $x(2)=1$.
3. **Uso de los tres puntos ($\dots$):**
   - **Sin extensión explícita (o con ceros hacia los lados):** Si a la izquierda o a la derecha de la secuencia no se especifican más valores, se interpreta que la señal vale **`0`** en todos esos índices restantes.
   - **Con tres puntos al inicio o al final:** Cuando aparecen tres puntos pegados a una secuencia infinita (por ejemplo, $\{ \dots, 2, 2, 5, 1 \}$), indican que el patrón o valor del extremo continúa indefinidamente hacia ese lado; si no se especifica nada más allá de los valores dados, el resto se rellena con ceros.

---

### Laboratorio Interactivo en Python

Para experimentar con estas cuatro representaciones al mismo tiempo, ejecuta el script `Graficar_muestreo_grafico.py`:
- Ingresa cualquier lista de números separados por comas.
- Haz clic sobre uno de los botones generados para mover la **flecha ($n=0$)** y observa cómo cambian la ecuación funcional, la tabla y la secuencia.
- Activa o desactiva las casillas de **tres puntos** para comprobar cómo se extiende la señal hacia $-\infty$ y $+\infty$.
