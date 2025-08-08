import tkinter as tk
from tkinter import messagebox
import random

opciones = ["Piedra", "Papel", "Tijera"]

contador_jugador = 0
contador_pc = 0

def determinar_resultado(player, skyNet):
    if player == skyNet:
        return "Empate"
    elif (player == "Piedra" and skyNet == "Tijera") or \
         (player == "Papel" and skyNet == "Piedra") or \
         (player == "Tijera" and skyNet == "Papel"):
        return "Ganaste"
    else:
        return "Perdiste"

def jugar(ppt_player):
    global contador_jugador, contador_pc

    nombre = entrada_nombre.get().strip()
    if not nombre:
        messagebox.showwarning("Advertencia", "Ingresa tu nombre")
        return

    ppt_pc = random.choice(opciones)
    resultado = determinar_resultado(ppt_player, ppt_pc)

    if resultado == "Ganaste":
        contador_jugador += 1
    elif resultado == "Perdiste":
        contador_pc += 1

    mensaje = (
        f"Jugador: {nombre}\n"
        f"Tu elegiste: {ppt_player}\n"
        f"Computador: {ppt_pc}\n"
        f"Resultado: {resultado}"
    )
    messagebox.showinfo("Resultado", mensaje)

    texto_resultado = f"{nombre} eligio {ppt_player}, Computador eligio {ppt_pc}: {resultado}"
    historial_text.insert(tk.END, texto_resultado + "\n")
    historial_text.see(tk.END)

    actualizar_contadores()

def actualizar_contadores():
    etiqueta_contador.config(
        text=f"|Jugador: {contador_jugador}|VS| Computador: {contador_pc}|"
    )

ventana = tk.Tk()
ventana.title("JakenPon")

tk.Label(ventana, text="Ingresa tu nombre:").pack(pady=5)
entrada_nombre = tk.Entry(ventana)
entrada_nombre.pack(pady=5)

img_piedra = tk.PhotoImage(file="Piedra.png").subsample(3, 3)
img_papel = tk.PhotoImage(file="Papel.png").subsample(3, 3)
img_tijera = tk.PhotoImage(file="Tijera.png").subsample(3, 3)

imagenes = {
    "Piedra": img_piedra,
    "Papel": img_papel,
    "Tijera": img_tijera
}

frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=10)

tk.Button(frame_botones, image=imagenes["Piedra"], command=lambda: jugar("Piedra")).grid(row=0, column=0, padx=10)
tk.Button(frame_botones, image=imagenes["Papel"], command=lambda: jugar("Papel")).grid(row=0, column=1, padx=10)
tk.Button(frame_botones, image=imagenes["Tijera"], command=lambda: jugar("Tijera")).grid(row=0, column=2, padx=10)

etiqueta_contador = tk.Label(ventana, text="|Jugador: 0 |VS| Computador: 0|")
etiqueta_contador.pack(pady=5)

tk.Label(ventana, text="Historial:").pack(pady=5)
historial_text = tk.Text(ventana, height=10, width=60, state=tk.NORMAL)
historial_text.pack(padx=10, pady=5)

ventana.mainloop()