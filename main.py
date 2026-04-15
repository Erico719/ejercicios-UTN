
import tkinter as tk
import random
import string

# --- DATOS ---
categorias = {
    "Animales": ["gato", "perro", "loro", "vaca"],
    "Comida": ["pan", "pizza", "flan", "arroz"],
    "Objetos": ["mesa", "silla", "cama", "vaso"]
}

# Para no repetir palabras
palabras_usadas = {cat: [] for cat in categorias}

# --- VARIABLES ---
categoria_actual = ""
palabra_secreta = ""
letras_adivinadas = []
intentos = 5
nombre = ""

# --- VENTANA ---
ventana = tk.Tk()
ventana.title("🎮 Ahorcado PRO")
ventana.geometry("500x500")
ventana.config(bg="#E8F5E9")

# --- SONIDOS ---
try:
    import winsound
    def sonido_ganar():
        winsound.Beep(1000, 300)
    def sonido_perder():
        winsound.Beep(400, 600)
except:
    def sonido_ganar():
        print("GANASTE!")
    def sonido_perder():
        print("PERDISTE!")

# -------- PANTALLA INICIO --------
frame_inicio = tk.Frame(ventana, bg="#E8F5E9")

tk.Label(frame_inicio, text="¿Cómo te llamás?", font=("Arial", 16), bg="#E8F5E9").pack(pady=10)
entrada_nombre = tk.Entry(frame_inicio, font=("Arial", 14))
entrada_nombre.pack()

tk.Label(frame_inicio, text="Elegí una categoría", font=("Arial", 14), bg="#E8F5E9").pack(pady=10)

categoria_var = tk.StringVar(value="Animales")

for cat in categorias:
    tk.Radiobutton(frame_inicio, text=cat, variable=categoria_var, value=cat,
                   bg="#E8F5E9", font=("Arial", 12)).pack()

# -------- PANTALLA JUEGO --------
frame_juego = tk.Frame(ventana, bg="#E8F5E9")

label_bienvenida = tk.Label(frame_juego, text="", font=("Arial", 14), bg="#E8F5E9")
label_bienvenida.pack()

label_categoria = tk.Label(frame_juego, text="", font=("Arial", 12), bg="#E8F5E9")
label_categoria.pack()

canvas = tk.Canvas(frame_juego, width=200, height=200, bg="white")
canvas.pack(pady=10)

label_palabra = tk.Label(frame_juego, text="", font=("Arial", 22), bg="#E8F5E9")
label_palabra.pack()

label_intentos = tk.Label(frame_juego, text="", font=("Arial", 12), bg="#E8F5E9")
label_intentos.pack()

resultado = tk.Label(frame_juego, text="", font=("Arial", 14), bg="#E8F5E9")
resultado.pack()

frame_opciones = tk.Frame(frame_juego, bg="#E8F5E9")
frame_opciones.pack(pady=10)

# -------- FUNCIONES --------
def elegir_palabra():
    global palabra_secreta

    disponibles = [p for p in categorias[categoria_actual] if p not in palabras_usadas[categoria_actual]]

    # Si ya usó todas, reinicia lista
    if not disponibles:
        palabras_usadas[categoria_actual] = []
        disponibles = categorias[categoria_actual]

    palabra_secreta = random.choice(disponibles)
    palabras_usadas[categoria_actual].append(palabra_secreta)

def mostrar_palabra():
    texto = ""
    for l in palabra_secreta:
        texto += l + " " if l in letras_adivinadas else "_ "
    label_palabra.config(text=texto)

def actualizar_intentos():
    label_intentos.config(text=f"❤️ Vidas: {intentos}")

def dibujar_ahorcado():
    canvas.delete("all")
    if intentos <= 4:
        canvas.create_oval(80, 20, 120, 60)
    if intentos <= 3:
        canvas.create_line(100, 60, 100, 120)
    if intentos <= 2:
        canvas.create_line(100, 80, 70, 100)
    if intentos <= 1:
        canvas.create_line(100, 80, 130, 100)
    if intentos == 0:
        canvas.create_line(100, 120, 80, 150)
        canvas.create_line(100, 120, 120, 150)

def generar_opciones():
    for w in frame_opciones.winfo_children():
        w.destroy()

    faltantes = [l for l in palabra_secreta if l not in letras_adivinadas]
    if not faltantes:
        return

    correcta = random.choice(faltantes)

    incorrectas = []
    while len(incorrectas) < 2:
        letra = random.choice(string.ascii_lowercase)
        if letra not in palabra_secreta:
            incorrectas.append(letra)

    opciones = [correcta] + incorrectas
    random.shuffle(opciones)

    for letra in opciones:
        tk.Button(frame_opciones, text=letra.upper(),
                  font=("Arial", 18), width=4, bg="#81C784",
                  command=lambda l=letra: elegir_letra(l)).pack(side="left", padx=5)

def elegir_letra(letra):
    global intentos

    if letra in letras_adivinadas:
        return

    letras_adivinadas.append(letra)

    if letra not in palabra_secreta:
        intentos -= 1

    mostrar_palabra()
    actualizar_intentos()
    dibujar_ahorcado()

    if all(l in letras_adivinadas for l in palabra_secreta):
        resultado.config(text=f"🎉 ¡Ganaste {nombre}!")
        sonido_ganar()
        ventana.after(2500, reiniciar)

    elif intentos == 0:
        resultado.config(text=f"💀 Perdiste. Era '{palabra_secreta}'")
        sonido_perder()
        ventana.after(3000, reiniciar)
    else:
        generar_opciones()

def empezar_juego():
    global nombre, categoria_actual, letras_adivinadas, intentos

    nombre = entrada_nombre.get() or "Jugador"
    categoria_actual = categoria_var.get()

    letras_adivinadas = []
    intentos = 5

    elegir_palabra()

    frame_inicio.pack_forget()
    frame_juego.pack()

    label_bienvenida.config(text=f"¡Vamos {nombre}! 😊")
    label_categoria.config(text=f"Categoría: {categoria_actual}")

    mostrar_palabra()
    actualizar_intentos()
    dibujar_ahorcado()
    generar_opciones()

def reiniciar():
    global letras_adivinadas, intentos

    letras_adivinadas = []
    intentos = 5

    elegir_palabra()  # ← ahora SIEMPRE cambia palabra

    resultado.config(text="")
    mostrar_palabra()
    actualizar_intentos()
    dibujar_ahorcado()
    generar_opciones()

# -------- BOTÓN --------
tk.Button(frame_inicio, text="Jugar", font=("Arial", 14), command=empezar_juego).pack(pady=10)

frame_inicio.pack()
ventana.mainloop()