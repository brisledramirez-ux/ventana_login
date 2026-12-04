import tkinter as tk  
from interfaz import VentanaLogin


if __name__ == "__main__":
    ventana = tk.Tk()  # Crear una sola raíz.
    app = VentanaLogin(ventana)  # Construir interfaz.
    ventana.mainloop()