from fractions import Fraction
import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
import numpy as np


def analizar_senales():
    opcion = combo_preset.get()
    N_ventana = 50  # Ventana [-N, N] para estimar energía y potencia
    n = np.arange(-15, 16)
    n_largo = np.arange(-N_ventana, N_ventana + 1)

    try:
        if opcion == "1. Secuencia personalizada":
            vals = [
                float(x.strip())
                for x in entry_seq.get().split(",")
                if x.strip()
            ]
            if not vals:
                raise ValueError("Ingresa al menos un número.")
            idx0 = int(entry_n0.get())
            if idx0 < 0 or idx0 >= len(vals):
                raise ValueError(
                    f"El índice de n=0 debe estar entre 0 y {len(vals)-1}."
                )

            def x_func(k_arr):
                res = np.zeros_like(k_arr, dtype=float)
                for i, v in enumerate(vals):
                    pos = i - idx0
                    res[k_arr == pos] = v
                return res

            info_per = "Aperiódica (secuencia de duración finita)"

        elif opcion == "2. Exponencial causal (0.7)^n u[n]":

            def x_func(k_arr):
                return np.where(k_arr >= 0, (0.7) ** k_arr, 0.0)

            info_per = "Aperiódica (decae hacia 0 sin repetirse)"

        elif opcion == "3. Coseno periódico cos(π/4 · n)":

            def x_func(k_arr):
                return np.cos((np.pi / 4) * k_arr)

            # w0 / (2*pi) = (pi/4) / (2*pi) = 1/8 -> Período N = 8
            frac = Fraction(1, 8)
            info_per = f"Periódica con período fundamental N = {frac.denominator} muestras"

        elif opcion == "4. Coseno aperiódico cos(1 · n)":

            def x_func(k_arr):
                return np.cos(1.0 * k_arr)

            info_per = (
                "Aperiódica (ω₀ / 2π = 1 / 2π es irracional; N no es entero)"
            )

        elif opcion == "5. Rampa causal n · u[n]":

            def x_func(k_arr):
                return np.where(k_arr >= 0, k_arr.astype(float), 0.0)

            info_per = "Aperiódica (crece indefinidamente)"

        x_n = x_func(n)
        x_menos_n = x_func(-n)

        # --- 1. ENERGÍA Y POTENCIA ---
        x_largo = x_func(n_largo)
        energia = np.sum(np.abs(x_largo) ** 2)
        potencia = energia / (2 * N_ventana + 1)

        # Evaluar tendencia comparando N=50 vs N=200
        n_extra = np.arange(-200, 201)
        e_extra = np.sum(np.abs(x_func(n_extra)) ** 2)
        p_extra = e_extra / (2 * 200 + 1)

        if abs(e_extra - energia) < 1e-3 and e_extra > 0:
            tipo_ep = f"SEÑAL DE ENERGÍA (E∞ ≈ {e_extra:.4f}, P∞ = 0)"
        elif p_extra > 1e-3 and abs(p_extra - potencia) < 0.05 * max(
            p_extra, 1
        ):
            tipo_ep = f"SEÑAL DE POTENCIA (E∞ = ∞, P∞ ≈ {p_extra:.4f})"
        else:
            tipo_ep = (
                "NI DE ENERGÍA NI DE POTENCIA (E∞ → ∞ y P∞ → ∞)"
            )

        # --- 2. PARIDAD ---
        x_par = 0.5 * (x_n + x_menos_n)
        x_impar = 0.5 * (x_n - x_menos_n)

        if np.allclose(x_n, x_menos_n, atol=1e-6):
            tipo_par = "SEÑAL PAR (x[-n] = x[n])"
        elif np.allclose(x_n, -x_menos_n, atol=1e-6):
            tipo_par = "SEÑAL IMPAR (x[-n] = -x[n])"
        else:
            tipo_par = (
                "SIN SIMETRÍA PURA (se descompone en x_p[n] + x_i[n])"
            )

        # Mostrar diagnóstico en texto
        resumen = (
            f"• Energía vs. Potencia : {tipo_ep}\n"
            f"• Periodicidad         : {info_per}\n"
            f"• Simetría             : {tipo_par}"
        )
        lbl_resultado.config(text=resumen)

        # --- GRÁFICAS DE DESCOMPOSICIÓN PAR / IMPAR ---
        fig, axs = plt.subplots(3, 1, figsize=(9, 6.5), sharex=True)

        axs[0].stem(n, x_n, basefmt="k-")
        axs[0].set_title("Señal Original x[n]")
        axs[0].set_ylabel("x[n]")

        axs[1].stem(n, x_par, linefmt="C2-", markerfmt="C2o", basefmt="k-")
        axs[1].set_title("Componente Par:  x_p[n] = 0.5 · (x[n] + x[-n])")
        axs[1].set_ylabel("x_p[n]")

        axs[2].stem(n, x_impar, linefmt="C1-", markerfmt="C1o", basefmt="k-")
        axs[2].set_title("Componente Impar:  x_i[n] = 0.5 · (x[n] - x[-n])")
        axs[2].set_ylabel("x_i[n]")
        axs[2].set_xlabel("Índice de muestra n")

        for ax in axs:
            ax.axvline(0, color="red", linestyle="--", alpha=0.4)
            ax.grid(True, linestyle=":", alpha=0.6)
            ax.set_xticks(n)

        plt.tight_layout()
        plt.show()

    except Exception as e:
        messagebox.showerror("Error", str(e))


def actualizar_campos(event=None):
    estado = (
        "normal"
        if combo_preset.get() == "1. Secuencia personalizada"
        else "disabled"
    )
    entry_seq.config(state=estado)
    entry_n0.config(state=estado)


# Interfaz gráfica
root = tk.Tk()
root.title("Clasificador de Señales en Tiempo Discreto")

tk.Label(root, text="Selecciona un ejemplo o ingresa tu secuencia:").pack(
    pady=(10, 2)
)
combo_preset = ttk.Combobox(
    root,
    width=42,
    state="readonly",
    values=[
        "1. Secuencia personalizada",
        "2. Exponencial causal (0.7)^n u[n]",
        "3. Coseno periódico cos(π/4 · n)",
        "4. Coseno aperiódico cos(1 · n)",
        "5. Rampa causal n · u[n]",
    ],
)
combo_preset.current(0)
combo_preset.pack(pady=4)
combo_preset.bind("<<ComboboxSelected>>", actualizar_campos)

frame_custom = tk.Frame(root)
frame_custom.pack(pady=5)
tk.Label(frame_custom, text="Secuencia:").grid(row=0, column=0, padx=4)
entry_seq = tk.Entry(frame_custom, width=22)
entry_seq.insert(0, "1, 2, 4, 1")
entry_seq.grid(row=0, column=1, padx=4)

tk.Label(frame_custom, text="Índice de n=0:").grid(row=0, column=2, padx=4)
entry_n0 = tk.Entry(frame_custom, width=5)
entry_n0.insert(0, "1")
entry_n0.grid(row=0, column=3, padx=4)

tk.Button(
    root, text="Clasificar y Graficar", command=analizar_senales, bg="#d9ead3"
).pack(pady=8)

lbl_resultado = tk.Label(
    root,
    text="Presiona 'Clasificar y Graficar' para analizar la señal.",
    justify="left",
    font=("Consolas", 10),
    relief="groove",
    padx=10,
    pady=8,
)
lbl_resultado.pack(padx=12, pady=(0, 12), fill="x")

root.mainloop()
