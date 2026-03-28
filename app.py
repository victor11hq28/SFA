import customtkinter as ctk
from PIL import Image
import os
import sys

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

# =========================
# FUNCION DE CALCULO
# =========================
def calcular_dimensionamiento(V_carga, I_carga, horas_uso, HSP,
                             eficiencia, dias_autonomia, V_bateria,
                             DoD, factor_seguridad,
                             panel1_W, panel2_W, bat1_Ah, bat2_Ah):

    P_carga = V_carga * I_carga
    E_diaria = P_carga * horas_uso
    E_corregida = (E_diaria / eficiencia) * factor_seguridad

    C_bateria = (E_corregida * dias_autonomia) / (V_bateria * DoD)
    P_panel = E_corregida / HSP

    n_panel1 = int(-(-P_panel // panel1_W))
    n_panel2 = int(-(-P_panel // panel2_W))

    n_bat1 = int(-(-C_bateria // bat1_Ah))
    n_bat2 = int(-(-C_bateria // bat2_Ah))

    if V_bateria > V_carga:
        convertidor = "Buck"
    elif V_bateria < V_carga:
        convertidor = "Boost"
    else:
        convertidor = "No requerido"

    return {
        "P_carga": P_carga,
        "E_diaria": E_diaria,
        "C_bateria": C_bateria,
        "P_panel": P_panel,
        "convertidor": convertidor,
        "n_panel1": n_panel1,
        "n_panel2": n_panel2,
        "n_bat1": n_bat1,
        "n_bat2": n_bat2
    }


# =========================
# FUNCION BOTON
# =========================
def calcular():
    try:
        V = float(entry_voltaje.get())
        I = float(entry_corriente.get())
        h = float(entry_horas.get())
        HSP = float(entry_hsp.get())

        eficiencia = 0.8
        dias_autonomia = 1
        V_bateria = 12
        DoD = 0.5
        factor_seguridad = 1.2

        panel1 = 25
        panel2 = 200
        bat1 = 9
        bat2 = 25

        r = calcular_dimensionamiento(
            V, I, h, HSP,
            eficiencia, dias_autonomia, V_bateria,
            DoD, factor_seguridad,
            panel1, panel2, bat1, bat2
        )

        texto = f"""
Potencia de carga: {r['P_carga']:.2f} W
Energía diaria: {r['E_diaria']:.2f} Wh/día
Capacidad batería: {r['C_bateria']:.2f} Ah
Potencia panel: {r['P_panel']:.2f} W
Convertidor: {r['convertidor']}

Panel 25W: {r['n_panel1']} unidades
Panel 200W: {r['n_panel2']} unidades

Batería 9Ah: {r['n_bat1']} unidades
Batería 25Ah: {r['n_bat2']} unidades
"""

        resultado_texto.configure(text=texto)

    except:
        resultado_texto.configure(text="Error en los datos ingresados")


# =========================
# INTERFAZ
# =========================
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.geometry("800x550")
app.title("Dashboard FV - OTI")

# ===== HEADER =====
header_frame = ctk.CTkFrame(app)
header_frame.pack(fill="x", padx=10, pady=10)

# Logo
logo_img = ctk.CTkImage(
    light_image=Image.open(resource_path("logo.png")),
    dark_image=Image.open(resource_path("logo.png")),
    size=(320, 80)
)

logo_label = ctk.CTkLabel(header_frame, image=logo_img, text="")
logo_label.pack(side="left", padx=10)

# Textos
text_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
text_frame.pack(side="left")

titulo_label = ctk.CTkLabel(
    text_frame,
    text="Sistemas Fotovoltaicos Autónomos",
    font=("Arial", 22, "bold")
)
titulo_label.pack(anchor="w")

subtitulo_label = ctk.CTkLabel(
    text_frame,
    text="Tech Lab - OTI | Universidad Nacional de Ingeniería",
    font=("Arial", 14)
)
subtitulo_label.pack(anchor="w")

# ===== INPUTS =====
frame_inputs = ctk.CTkFrame(app)
frame_inputs.pack(pady=15)

ctk.CTkLabel(frame_inputs, text="Voltaje [V]").grid(row=0, column=0, padx=10, pady=5)
entry_voltaje = ctk.CTkEntry(frame_inputs)
entry_voltaje.grid(row=0, column=1)

ctk.CTkLabel(frame_inputs, text="Corriente [A]").grid(row=1, column=0, padx=10, pady=5)
entry_corriente = ctk.CTkEntry(frame_inputs)
entry_corriente.grid(row=1, column=1)

ctk.CTkLabel(frame_inputs, text="Horas de uso").grid(row=2, column=0, padx=10, pady=5)
entry_horas = ctk.CTkEntry(frame_inputs)
entry_horas.grid(row=2, column=1)

ctk.CTkLabel(frame_inputs, text="HSP").grid(row=3, column=0, padx=10, pady=5)
entry_hsp = ctk.CTkEntry(frame_inputs)
entry_hsp.grid(row=3, column=1)

# ===== BOTON =====
boton = ctk.CTkButton(app, text="Calcular", command=calcular)
boton.pack(pady=15)

# ===== RESULTADOS =====
resultado_texto = ctk.CTkLabel(app, text="", justify="left")
resultado_texto.pack(pady=10)

# RUN
app.mainloop()