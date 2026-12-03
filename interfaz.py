import tkinter as tk  
from tkinter import ttk, messagebox 

class VentanaLogin:
    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Sistema de login")
        self.raiz.geometry("690x440")

        self.correo = tk.StringVar()
        self.contraseña = tk.StringVar()

        formulario = ttk.LabelFrame(raiz, text="Inicio de sesion", padding=12)
        formulario.pack(fill="x", padx=15, pady=12)

        
        ttk.Label(formulario, text="Correo:").grid(row=0, column=0, sticky="w")
        self.txt_correo = ttk.Entry(formulario, textvariable=self.correo, width=30)
        self.txt_correo.grid(row=0, column=1, padx=8, pady=5)

        ttk.Button(formulario, text="Ingresar", command=self.intentar_ingreso).grid(
                    row=0, column=2, padx=12
                    )

        ttk.Label(formulario, text="Contraseña:").grid(row=1, column=0, sticky="w")
        self.txt_contraseña = ttk.Entry(formulario, textvariable=self.contraseña, width=30, show="*")
        self.txt_contraseña.grid(row=1, column=1, padx=8, pady=5)


    def intentar_ingreso(self):
        correo = self.correo.get()
        contraseña = self.contraseña.get()

        # Aquí puedes agregar la lógica para verificar el correo y la contraseña
        # if correo == ""

if __name__ == "__main__":
    ventana = tk.Tk()  # Crear una sola raíz.
    app = VentanaLogin(ventana)  # Construir interfaz.
    ventana.mainloop()
    
        

        