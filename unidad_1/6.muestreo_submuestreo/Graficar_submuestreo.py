import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

flecha_idx = None

def construir_secuencia(valores, flecha_idx, rango=(-10, 10), puntos_inicio=False, puntos_final=False, k=0, reflejar=False, mu=1):
    n_min, n_max = rango
    secuencia = {}

    for n in range(n_min, n_max + 1):
        # Transformación completa: Inversión, Escalamiento temporal (mu) y Desplazamiento (k)
        n_orig = ((-n if reflejar else n) * mu) - k

        i = n_orig + flecha_idx

        if i < 0:
            secuencia[n] = valores[0] if puntos_inicio else 0
        elif i >= len(valores):
            secuencia[n] = valores[-1] if puntos_final else 0
        else:
            secuencia[n] = valores[i]

    return secuencia

def seleccionar_flecha(idx):
    global flecha_idx
    flecha_idx = idx
    messagebox.showinfo("Flecha seleccionada", f"El índice {idx} fue marcado como inicio (n=0).")

def mostrar_vector():
    entrada = entry_vector.get()
    try:
        valores = [int(x.strip()) for x in entrada.split(",") if x.strip().lstrip('-').isdigit()]
    except ValueError:
        messagebox.showerror("Error", "Ingresa números válidos separados por comas.")
        return

    for widget in frame_vector.winfo_children():
        widget.destroy()

    for i, v in enumerate(valores):
        btn = tk.Button(frame_vector, text=str(v), command=lambda idx=i: seleccionar_flecha(idx))
        btn.pack(side="left", padx=5)

def graficar():
    try:
        entrada = entry_vector.get()
        valores = [int(x.strip()) for x in entrada.split(",") if x.strip().lstrip('-').isdigit()]

        if flecha_idx is None:
            messagebox.showerror("Error", "Debes seleccionar un valor como flecha.")
            return

        puntos_inicio = var_inicio.get()
        puntos_final = var_final.get()
        reflejar = var_reflejar.get()

        n_min = int(entry_min.get())
        n_max = int(entry_max.get())
        
        k_str = entry_k.get().strip()
        k = int(k_str) if k_str else 0
        
        # Leer el valor del escalado mu (por defecto es 1)
        mu_str = entry_mu.get().strip()
        mu = int(mu_str) if mu_str else 1
        
        if mu == 0:
            messagebox.showerror("Error", "El valor de mu no puede ser 0.")
            return

        secuencia = construir_secuencia(valores, flecha_idx, (n_min, n_max), puntos_inicio, puntos_final, k, reflejar, mu)

        # Construcción dinámica de la etiqueta del eje Y
        n_term = f"n"
        if mu > 1:
            n_term = f"{mu}n"
        if reflejar:
            n_term = f"-{n_term}"
            
        if k > 0:
            ylabel_str = f"x[{n_term} - {k}]"
        elif k < 0:
            ylabel_str = f"x[{n_term} + {abs(k)}]"
        else:
            ylabel_str = f"x[{n_term}]"

        # Configuración de la gráfica
        plt.stem(list(secuencia.keys()), list(secuencia.values()))
        plt.xlabel("n")
        plt.ylabel(ylabel_str)
        plt.title(f"Transformación: {ylabel_str}")
        
        plt.axvline(x=0, color='r', linestyle='--', alpha=0.5)
        plt.axhline(y=0, color='black', linewidth=1)
        
        plt.grid(True)
        plt.show()

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un problema: {e}")

# ==========================
# Interfaz Tkinter
# ==========================
root = tk.Tk()
root.title("Calculadora DSP: Secuencias Discretas")

tk.Label(root, text="Vector (ej: 5,6,7,-9,2,1):").pack()
entry_vector = tk.Entry(root, width=40)
entry_vector.pack()

tk.Button(root, text="Mostrar vector", command=mostrar_vector).pack(pady=5)

frame_vector = tk.Frame(root)
frame_vector.pack(pady=5)

var_inicio = tk.BooleanVar()
tk.Checkbutton(root, text="Extensión infinita a la izquierda", variable=var_inicio).pack()

var_final = tk.BooleanVar()
tk.Checkbutton(root, text="Extensión infinita a la derecha", variable=var_final).pack()

var_reflejar = tk.BooleanVar()
tk.Checkbutton(root, text="Reflexión en el tiempo x(-n)", variable=var_reflejar, fg="blue").pack(pady=5)

tk.Label(root, text="Escalado temporal μ (Submuestreo, ej: 2):").pack()
entry_mu = tk.Entry(root, width=10)
entry_mu.insert(0, "1")
entry_mu.pack()

tk.Label(root, text="Desplazamiento k (Positivo=Atraso, Negativo=Adelanto):").pack()
entry_k = tk.Entry(root, width=10)
entry_k.insert(0, "0")
entry_k.pack()

tk.Label(root, text="Rango mínimo de n (ej: -10):").pack()
entry_min = tk.Entry(root, width=10)
entry_min.pack()

tk.Label(root, text="Rango máximo de n (ej: 10):").pack()
entry_max = tk.Entry(root, width=10)
entry_max.pack()

tk.Button(root, text="Graficar", command=graficar, bg="lightgray").pack(pady=10)

root.mainloop()
