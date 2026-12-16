import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons, Slider
import numpy as np

# Rango de muestras n
n = np.arange(-10, 16)

# Configuración inicial de la figura
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6))
plt.subplots_adjust(left=0.28, bottom=0.22, hspace=0.45)

# Parámetros iniciales
senal_actual = "Impulso δ[n]"
a_init = 0.8
w0_init = np.pi / 4


def calcular_senal(tipo, a, w0):
    if tipo == "Impulso δ[n]":
        y = np.where(n == 0, 1.0, 0.0)
        return y, None, r"$\delta[n] = 1$ si $n=0$; $0$ en otro caso"
    elif tipo == "Escalón u[n]":
        y = np.where(n >= 0, 1.0, 0.0)
        return y, None, r"$u[n] = 1$ si $n \geq 0$; $0$ si $n < 0$"
    elif tipo == "Rampa Λ[n]":
        y = np.where(n >= 0, n.astype(float), 0.0)
        return y, None, r"$\Lambda[n] = n$ si $n \geq 0$; $0$ si $n < 0$"
    elif tipo == "Exp. Real a^n":
        y = a**n
        return y, None, rf"$x[n] = ({a:.2f})^n$"
    elif tipo == "Exp. Compleja e^(jωn)":
        y_real = np.cos(w0 * n)
        y_imag = np.sin(w0 * n)
        return y_real, y_imag, rf"$e^{{j({w0:.2f})n}} = \cos(\omega_0 n) + j\sin(\omega_0 n)$"


def actualizar_grafica(val=None):
    a = slider_a.val
    w0 = slider_w0.val
    y1, y2, formula = calcular_senal(senal_actual, a, w0)

    ax1.clear()
    ax2.clear()

    # Gráfica principal (o Parte Real)
    ax1.stem(n, y1, basefmt="k-")
    ax1.axvline(0, color="red", linestyle="--", alpha=0.4)
    ax1.grid(True, linestyle=":", alpha=0.6)
    ax1.set_xticks(n)
    ax1.set_title(f"{senal_actual}  |  {formula}", fontsize=11)

    if y2 is None:
        ax1.set_ylabel("Amplitud x[n]")
        ax1.set_xlabel("n")
        ax2.set_visible(False)
    else:
        ax1.set_ylabel("Parte Real Re{x[n]}")
        ax2.set_visible(True)
        ax2.stem(n, y2, linefmt="C1-", markerfmt="C1o", basefmt="k-")
        ax2.axvline(0, color="red", linestyle="--", alpha=0.4)
        ax2.grid(True, linestyle=":", alpha=0.6)
        ax2.set_xticks(n)
        ax2.set_ylabel("Parte Imag Im{x[n]}")
        ax2.set_xlabel("n")

    fig.canvas.draw_idle()


# Selector de señal (RadioButtons)
ax_radio = plt.axes([0.03, 0.45, 0.20, 0.40], facecolor="#f4f4f4")
radio = RadioButtons(
    ax_radio,
    (
        "Impulso δ[n]",
        "Escalón u[n]",
        "Rampa Λ[n]",
        "Exp. Real a^n",
        "Exp. Compleja e^(jωn)",
    ),
)


def cambiar_senal(label):
    global senal_actual
    senal_actual = label
    actualizar_grafica()


radio.on_clicked(cambiar_senal)

# Sliders para base real 'a' y frecuencia 'w0'
ax_a = plt.axes([0.28, 0.10, 0.62, 0.03])
slider_a = Slider(
    ax_a, "Base real (a)", -1.5, 1.5, valinit=a_init, valstep=0.05
)

ax_w0 = plt.axes([0.28, 0.04, 0.62, 0.03])
slider_w0 = Slider(
    ax_w0, "Frecuencia ω₀ [rad]", 0.0, 2 * np.pi, valinit=w0_init, valstep=0.05
)

slider_a.on_changed(actualizar_grafica)
slider_w0.on_changed(actualizar_grafica)

actualizar_grafica()
plt.show()
