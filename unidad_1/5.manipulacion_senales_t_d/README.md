# 5. Manipulación (Transformación) en el Tiempo de Señales en Tiempo Discreto

La manipulación en el tiempo consiste en modificar el índice independiente $n$ de una señal discreta $x[n]$ (o $x(n)$) sin alterar los valores de amplitud de cada muestra. Las operaciones fundamentales sobre el eje temporal son el **desplazamiento** y la **reflexión**[cite: 2, 3].

---

## 1. Desplazamiento en el Tiempo: $\text{TD}_k[x(n)] = x(n - k)$

Consiste en recorrer la señal a lo largo del eje $n$ mediante un desplazamiento entero $k \in \mathbb{Z}$[cite: 3]:

- **Si $k > 0$ (positivo):** resulta en un **atraso** de $k$ muestras (la señal se recorre hacia la derecha en el eje $n$)[cite: 3].
- **Si $k < 0$ (negativo):** resulta en un **adelanto** de $|k|$ muestras (la señal se recorre hacia la izquierda en el eje $n$)[cite: 3].

> **Nota práctica:** Solo es posible *adelantar* una señal en el tiempo si ya está almacenada previamente en memoria (procesamiento fuera de línea o por bloques); en **tiempo real** no podemos acceder a muestras futuras antes de que ocurran[cite: 3].

### Ejemplo de desplazamiento

**Señal original $x(n)$:**

<img width="594" height="457" alt="image" src="https://github.com/user-attachments/assets/79c1028f-24f6-41ee-81d5-c728fb00f398" />

**Caso 1 — Atraso de $3$ muestras ($k = 3 \implies x(n - 3)$):**

<img width="599" height="457" alt="image" src="https://github.com/user-attachments/assets/0a5b928b-14f4-45f6-9792-acc7e49586e6" />

**Caso 2 — Adelanto de $2$ muestras ($k = -2 \implies x(n - (-2)) = x(n + 2)$):**

<img width="603" height="462" alt="image" src="https://github.com/user-attachments/assets/118d1db0-a4f9-4d26-9217-e1d76200ad96" />

---

## 2. Reflexión Temporal (*Folding*): $\text{FD}[x(n)] = x(-n)$

La reflexión (o inversión temporal) "voltea" o espeja la señal respecto al origen $n = 0$: el valor que estaba en $n$ pasa a ubicarse en $-n$[cite: 2, 3].

**Señal original $x(n)$:**

<img width="579" height="458" alt="image" src="https://github.com/user-attachments/assets/58942870-c270-4152-b732-7159336014e7" />

**Señal reflejada $x(-n)$:**

<img width="584" height="465" alt="image" src="https://github.com/user-attachments/assets/bbe8c0a6-6ecf-41ec-b927-32c2cfa56edb" />

---

## 3. Combinación de Desplazamiento y Reflexión (No son conmutativas)

Cuando aplicamos **ambas** transformaciones sobre una misma señal, **el orden importa**: el desplazamiento y la reflexión **no son conmutativos**[cite: 3]:

$$\text{TD}_k\big[\text{FD}[x(n)]\big] \neq \text{FD}\big[\text{TD}_k[x(n)]\big]$$

### Ejemplo comparativo con $k = 2$

**Señal original $x(n)$:**

<img width="581" height="437" alt="image" src="https://github.com/user-attachments/assets/f6b52310-9d43-4b7b-92ee-d1a6cee58b60" />

#### Caso A: Primero reflexión $\text{FD}[x(n)]$ y luego atraso de $2$ muestras $\text{TD}_2[\text{FD}[x(n)]]$

1. Se refleja primero $x(n)$ para obtener $x(-n)$[cite: 3]:

<img width="598" height="465" alt="image" src="https://github.com/user-attachments/assets/1234684d-89f2-4306-b349-010891d4db63" />

2. Después se aplica el desplazamiento con $k = 2$ sobre la señal ya reflejada[cite: 3]:

<img width="596" height="449" alt="image" src="https://github.com/user-attachments/assets/2c79baed-265f-4894-b4eb-66dd025b82ff" />

#### Caso B: Primero desplazamiento $\text{TD}_2[x(n)]$ y luego reflexión $\text{FD}[\text{TD}_2[x(n)]]$

1. Primero se desplaza $x(n)$ con $k = 2$[cite: 3]:

<img width="590" height="449" alt="image" src="https://github.com/user-attachments/assets/dbd892d3-7ceb-4de7-98cb-3d35c5b8def8" />

2. Después se aplica la reflexión temporal al resultado anterior[cite: 3]:

<img width="617" height="476" alt="image" src="https://github.com/user-attachments/assets/f77f0ad0-d4f8-47f1-9a30-1f3f604904f9" />

> **Observación:** Al comparar las gráficas finales del Caso A y del Caso B se ve claramente que los resultados son distintos, confirmando que $\text{TD}_k[\text{FD}[x(n)]] \neq \text{FD}[\text{TD}_k[x(n)]]$[cite: 3].

---

## 4. Laboratorio Interactivo (`Graficar_señales_con_k_-n.py`)

El script permite ingresar un vector, elegir qué muestra corresponde a $n = 0$ haciendo clic sobre su botón, activar la extensión por tres puntos al inicio o al final, marcar la casilla de **reflexión** y probar distintos valores enteros de desplazamiento $k$[cite: 2].

- **Recomendación al probar:** Cambia primero $k$ con la reflexión desactivada para aislar atrasos y adelantos, y luego prueba activar la reflexión en distintos pasos para comprobar visualmente la no conmutatividad[cite: 2, 3].
