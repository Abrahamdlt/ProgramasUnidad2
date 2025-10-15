from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes

def Ventana():  # Función que crea la ventana principal / Function that creates main window
    def revisar():  # Función interna para validar usuario y contraseña / Internal function to validate user and password
        try:
            u = str(us.get())  # Obtiene el texto del Entry de usuario / Get text from user Entry
            p = str(pas.get())  # Obtiene el texto del Entry de contraseña / Get text from password Entry
            if u == 'admin' and p == '12345':  # Verifica credenciales / Check credentials
                messagebox.showinfo('Validacion','Usuario y contraseña correctos.')  # Muestra mensaje correcto / Show success message
            else:
                messagebox.showerror('Validacion','Usuario y contraseña incorrectos.')  # Muestra mensaje incorrecto / Show error message
        except ValueError:  # Captura errores de conversión / Catch conversion errors
            messagebox.showerror('Error','Introduce datos.')  # Muestra error / Show error

    ven = Tk()  # Crea ventana principal / Create main window
    ven.title('Programa 1 con ventanas')  # Título de la ventana / Window title
    ven.geometry('400x200')  # Tamaño de la ventana / Window size
    Label(ven,text='Usuario').pack(pady=10)  # Etiqueta Usuario / User label
    us = Entry(ven)  # Caja de entrada para usuario / Entry for user
    us.pack(pady=3)
    Label(ven,text='Password').pack(pady=10)  # Etiqueta Password / Password label
    pas = Entry(ven)  # Caja de entrada para contraseña / Entry for password
    pas.pack(pady=3)
    Button(ven, text='Aceptar', command=revisar).pack(pady=10)  # Botón para validar / Button to validate

    ven.mainloop()  # Ejecuta loop principal de la ventana / Run main window loop

if __name__== '__main__':  # Código principal / Main code
    Ventana()  # Llama a la función Ventana / Call Ventana function