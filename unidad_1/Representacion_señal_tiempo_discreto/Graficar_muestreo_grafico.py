from collections import defaultdict
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

flecha_idx = 0  # Por defecto, n=0 es el primer elemento (índice 0)


def parsear_valores(entrada):
    valores = []
    for item in entrada.split(","):
        item = item.strip()
        if item:
            val = float(item)
            valores.append(int(val) if val.is_integer() else val)
    return valores


def construir_secuencia(
    valores, flecha_idx, rango=(-5, 5), puntos_inicio=False, puntos_final=False
):
    n_min, n_max = rango
    secuencia = {}

    # Extensión hacia la izquierda (n < -flecha_idx)
    n_inicio_sec = -flecha_idx
    for n in range(n_min, n_inicio_sec):
        secuencia[n] = valores[0] if puntos_inicio else 0

    # Valores centrales definidos explícitamente
    for i, v in enumerate(valores):
        n = i - flecha_idx
        secuencia[n] = v

    # Extensión hacia la derecha (n > len(valores) - 1 - flecha_idx)
    n_fin_sec = len(valores) - 1 - flecha_idx
    for n in range(n_fin_sec + 1, n_max + 1):
        secuencia[n] = valores[-1] if puntos_final else 0

    return dict(sorted(secuencia.items()))


def generar_representaciones(
    valores, flecha_idx, puntos_inicio, puntos_final, rango_tabla
):
    # 1. Representación Funcional
    agrupados = defaultdict(list)
    for i, v in enumerate(valores):
        if v != 0:
            agrupados[v].append(i - flecha_idx)

    lineas_func = ["x(n) = {"]
    for v, indices in agrupados.items():
        idx_str = ", ".join(map(str, indices))
        lineas_func.append(f"    {v},   para n = {idx_str}")

    if puntos_inicio:
        lineas_func.append(
            f"    {valores[0]},   para n < {-flecha_idx} (extensión ...)"
        )
    if puntos_final:
        lineas_func.append(
            f"    {valores[-1]},   para n > {len(valores) - 1 - flecha_idx} (extensión ...)"
        )

    if not puntos_inicio or not puntos_final:
        lineas_func.append("    0,   en otro caso")
    lineas_func.append("}")
    texto_funcional = "\n".join(lineas_func)

    # 2. Representación Tabular
    sec_tabla = construir_secuencia(
        valores, flecha_idx, rango_tabla, puntos_inicio, puntos_final
    )
    cols_n = [f"{n:>4}" for n in sec_tabla.keys()]
    cols_x = [f"{v:>4}" for v in sec_tabla.values()]

    linea_n = "   n | ... " + " ".join(cols_n) + " ..."
    linea_x = "x(n) | ... " + " ".join(cols_x) + " ..."
    sep = "-" * len(linea_n)
    texto_tabular = f"{linea_n}\n{sep}\n{linea_x}"

    # 3. Representación como Secuencia con marca en n=0
    elementos_str = [str(v) for v in valores]
    prefijo = "..., " if puntos_inicio else "..., 0, "
    sufijo = ", ..." if puntos_final else ", 0, ..."

    cuerpo = ", ".join(elementos_str)
    linea_sec = f"x(n) = {{{prefijo}{cuerpo}{sufijo}}}"

    # Calcular posición visual de la flecha debajo del elemento en flecha_idx
    offset = len(f"x(n) = {{{prefijo}")
    for i in range(flecha_idx):
        offset += len(elementos_str[i]) + 2  # +2 por ", "
    centro_elem = len(elementos_str[flecha_idx]) // 2
    linea_flecha = " " * (offset + centro_elem) + "↑ (n=0)"

    texto_secuencia = f"{linea_sec}\n{linea_flecha}"

    return texto_funcional, texto_tabular, texto_secuencia


def seleccionar_flecha(idx):
    global flecha_idx
    flecha_idx = idx
    lbl_estado.config(
        text=f"Origen seleccionado: índice {idx} → n = 0", fg="green"
    )


def mostrar_vector():
    global flecha_idx
    try:
        valores = parsear_valores(entry_vector.get())
        if not valores:
            raise ValueError("Ingresa al menos un número.")
        flecha_idx = 0
        lbl_estado.config(
            text="Origen por defecto: índice 0 → n = 0 (haz clic en otro número para cambiar)",
            fg="blue",
        )

        for widget in frame_vector.winfo_children():
            widget.destroy()

        for i, v in enumerate(valores):
            btn = tk.Button(
                frame_vector,
                text=str(v),
                width=4,
                command=lambda idx=i: seleccionar_flecha(idx),
            )
            btn.pack(side="left", padx=3)
    except Exception as e:
        messagebox.showerror("Error de formato", f"Revisa los valores: {e}")


def procesar_y_graficar():
    try:
        valores = parsear_valores(entry_vector.get())
        if not valores:
            messagebox.showerror("Error", "Ingresa una secuencia válida.")
            return

        idx_actual = flecha_idx if flecha_idx < len(valores) else 0
        puntos_inicio = var_inicio.get()
        puntos_final = var_final.get()

        n_min = int(entry_min.get())
        n_max = int(entry_max.get())
        if n_min >= n_max:
            messagebox.showerror(
                "Error", "El rango mínimo debe ser menor que el máximo."
            )
            return

        # Generar textos de representación
        func_txt, tab_txt, sec_txt = generar_representaciones(
            valores, idx_actual, puntos_inicio, puntos_final, (n_min, n_max)
        )

        txt_salida.config(state="normal")
        txt_salida.delete("1.0", tk.END)
        txt_salida.insert(
            tk.END, f"1) REPRESENTACIÓN FUNCIONAL:\n{func_txt}\n\n"
        )
        txt_salida.insert(tk.END, f"2) REPRESENTACIÓN TABULAR:\n{tab_txt}\n\n")
        txt_salida.insert(
            tk.END, f"3) REPRESENTACIÓN COMO SECUENCIA:\n{sec_txt}"
        )
        txt_salida.config(state="disabled")

        # Graficar
        secuencia = construir_secuencia(
            valores, idx_actual, (n_min, n_max), puntos_inicio, puntos_final
        )
        plt.figure(figsize=(9, 4.5))
        plt.stem(list(secuencia.keys()), list(secuencia.values()), basefmt="k-")
        plt.axvline(
            0, color="red", linestyle="--", alpha=0.5, label="Origen (n = 0)"
        )
        plt.xlabel("Índice de muestra (n)")
        plt.ylabel("Amplitud x[n]")
        plt.title("Representación Gráfica en Tiempo Discreto")
        plt.xticks(list(secuencia.keys()))
        plt.grid(True, linestyle=":", alpha=0.6)
        plt.legend()
        plt.tight_layout()
        plt.show()

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema: {e}")


# Interfaz Tkinter
root = tk.Tk()
root.title("Representación de Señales en Tiempo Discreto")

tk.Label(
    root, text="Valores de la secuencia separados por coma (ej: 1, 4, 1):"
).pack(pady=(10, 2))
entry_vector = tk.Entry(root, width=40)
entry_vector.insert(0, "1, 4, 1")
entry_vector.pack()

tk.Button(
    root, text="Cargar valores para elegir n = 0", command=mostrar_vector
).pack(pady=5)

frame_vector = tk.Frame(root)
frame_vector.pack(pady=2)

lbl_estado = tk.Label(
    root, text="Origen por defecto: primer valor (n = 0)", fg="blue"
)
lbl_estado.pack()

frame_checks = tk.Frame(root)
frame_checks.pack(pady=5)
var_inicio = tk.BooleanVar()
tk.Checkbutton(
    frame_checks,
    text="Tres puntos al inicio (extiende primer valor)",
    variable=var_inicio,
).pack(anchor="w")
var_final = tk.BooleanVar()
tk.Checkbutton(
    frame_checks,
    text="Tres puntos al final (extiende último valor)",
    variable=var_final,
).pack(anchor="w")

frame_rango = tk.Frame(root)
frame_rango.pack(pady=5)
tk.Label(frame_rango, text="n mínimo:").pack(side="left")
entry_min = tk.Entry(frame_rango, width=6)
entry_min.insert(0, "-3")
entry_min.pack(side="left", padx=(2, 10))

tk.Label(frame_rango, text="n máximo:").pack(side="left")
entry_max = tk.Entry(frame_rango, width=6)
entry_max.insert(0, "5")
entry_max.pack(side="left", padx=2)

tk.Button(
    root,
    text="Generar Representaciones y Graficar",
    command=procesar_y_graficar,
    bg="#d9ead3",
).pack(pady=8)

txt_salida = tk.Text(
    root, height=16, width=68, font=("Consolas", 10), state="disabled"
)
txt_salida.pack(padx=10, pady=(0, 10))

mostrar_vector()
root.mainloop()
