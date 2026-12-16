import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import numpy as np

# Parámetros iniciales
f_init = 3.0  # Frecuencia de la señal [Hz]
fs_init = 20.0  # Frecuencia de muestreo [Hz] -> Ts = 1/fs, f_Nyquist = fs/2
v_ref = 3.3  # Referencia típica de voltaje [V] (ej. 3.3 V)
bits = 10
niveles = 2**bits  # 1024 niveles (0 a 1023)

t_max = 1.0
t_cont = np.linspace(0, t_max, 2000)

fig, ax = plt.subplots(figsize=(10, 5.2))
plt.subplots_adjust(bottom=0.25)


def senal_continua(t, f):
    # Centrada en v_ref/2 con amplitud (v_ref/2)*0.9 para simular señal unipolar de DAC
    amp = 0.45 * v_ref
    offset = 0.5 * v_ref
    return offset + amp * np.sin(2 * np.pi * f * t)


def actualizar(val=None):
    f = slider_f.val
    fs = slider_fs.val
    ts = 1.0 / fs
    f_nyq = fs / 2.0

    n_muestras = np.arange(0, int(np.floor(t_max * fs)) + 1)
    t_disc = n_muestras * ts

    y_cont = senal_continua(t_cont, f)
    y_raw = senal_continua(t_disc, f)

    # Cuantización a 10 bits (0 .. 1023)
    codigos = np.clip(np.round((y_raw / v_ref) * (niveles - 1)), 0, niveles - 1)
    y_dac = (codigos / (niveles - 1)) * v_ref

    ax.clear()
    ax.plot(t_cont, y_cont, label=f"Señal continua (f = {f:.1f} Hz)", linewidth=1.6)
    ax.step(
        t_disc,
        y_dac,
        where="post",
        color="C2",
        alpha=0.85,
        label=f"Salida escalonada DAC {bits}-bit (0–{niveles-1})",
    )
    ax.stem(
        t_disc,
        y_dac,
        linefmt="C1-",
        markerfmt="C1o",
        basefmt="k-",
        label=f"Muestras cada Ts = {ts*1000:.1f} ms (fs = {fs:.1f} Hz)",
    )

    estado_nyq = "SIN ALIASING (f < fs/2)" if f < f_nyq else "¡ALIASING! (f >= fs/2)"
    ax.set_title(
        f"{estado_nyq}  |  Límite Nyquist (fs/2) = {f_nyq:.1f} Hz  |  ΔV = {v_ref/niveles*1000:.2f} mV",
        fontsize=10.5,
        color="darkgreen" if f < f_nyq else "crimson",
    )
    ax.set_xlabel("Tiempo t [s]")
    ax.set_ylabel("Voltaje [V]")
    ax.set_xlim(0, t_max)
    ax.set_ylim(-0.1, v_ref + 0.2)
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(loc="upper right", fontsize=8.5)
    fig.canvas.draw_idle()


ax_f = plt.axes([0.20, 0.11, 0.65, 0.035])
slider_f = Slider(ax_f, "Freq. señal f [Hz]", 0.5, 25.0, valinit=f_init, valstep=0.5)

ax_fs = plt.axes([0.20, 0.05, 0.65, 0.035])
slider_fs = Slider(
    ax_fs, "Freq. muestreo fs [Hz]", 4.0, 50.0, valinit=fs_init, valstep=1.0
)

slider_f.on_changed(actualizar)
slider_fs.on_changed(actualizar)

actualizar()
plt.show()
