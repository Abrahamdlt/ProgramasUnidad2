from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes

class Ventana():  # Clase principal de la ventana / Main window class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ven = Tk()  # Crea la ventana principal / Create main window
        self.ven.title('Programa 1 con ventanas')  # Título de la ventana / Window title
        self.ven.geometry('400x200')  # Tamaño de la ventana / Window size
        self.inicio()  # Llama al método inicio para construir los widgets / Call 'inicio' method to build widgets

    def inicio(self):  # Método para crear widgets iniciales / Method to create initial widgets
        Label(self.ven,text='Usuario').pack(pady=10)  # Etiqueta Usuario / User label
        self.us = Entry(self.ven)  # Entrada de texto para usuario / Entry for user
        self.us.pack(pady=3)
        # Entry es caja de entrada / Entry is a text box
        Label(self.ven,text='Password').pack(pady=10)  # Etiqueta Password / Password label
        self.pas = Entry(self.ven)  # Entrada de texto para contraseña / Entry for password
        self.pas.pack(pady=3)
        Button(self.ven, text='Aceptar', command=self.revisar).pack(pady=10)  # Botón para validar credenciales / Button to validate credentials
        self.ven.mainloop()  # Ejecuta el loop principal de la ventana / Run main window loop

    def revisar(self):  # Método para validar usuario y contraseña / Method to validate user and password
        try:
            u = str(self.us.get())  # Obtiene texto del Entry usuario / Get text from user Entry
            p = str(self.pas.get())  # Obtiene texto del Entry contraseña / Get text from password Entry
            if u == 'admin' and p == '12345':  # Verifica credenciales / Check credentials
                messagebox.showinfo('Validacion','Usuario y contraseña correctos.')  # Mensaje correcto / Success message
            else:
                messagebox.showerror('Validacion','Usuario y contraseña incorrectos.')  # Mensaje incorrecto / Error message
        except ValueError:  # Captura errores de conversión / Catch conversion errors
            messagebox.showerror('Error','Introduce datos.')  # Muestra error / Show error

if __name__== '__main__':  # Código principal / Main code
    Ventana()  # Crea instancia de la ventana / Create window instance