from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes
from validarRepaso import validar  # Importa clase validar desde validarRepaso / Import 'validar' class from validarRepaso

# .pack (solo hay columnas) / only columns
# .grid (tabla filas y columnas) / table with rows and columns
# .place (coordenadas) / position by coordinates
# x = columna / column
# y = fila / row
# height = altura / height
# width = anchura / width
# si tiene "self" es como decir que es global de la clase / self makes it global to the class

class Principal():  # Clase principal del programa / Main program class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ventana = Tk()  # Crea ventana principal / Create main window
        self.ventana.geometry('400x200')  # Tamaño de ventana / Window size
        self.lista = []  # Lista para guardar datos / List to store data
        self.valid = validar()  # Instancia de clase validar / Instance of 'validar' class

    def inicio(self):  # Método para crear la interfaz / Method to create UI
        Label(self.ventana, text="Programa de Python con TKInter").place(x=100,y=20)  # Etiqueta principal / Main label
        Label(self.ventana, text="Escribe un dato:").place(x=50,y=50)  # Etiqueta de entrada / Label for input
        self.dato = Entry(self.ventana)  # Caja de texto / Text entry
        self.dato.place(x=140,y=50, width=150)  # Posiciona caja de texto / Position text entry
        Button(self.ventana, text="Validar", command=self.validarDatos).place(x=140,y=80,width=150)  # Botón validar / Validate button
        self.mostrar = Label(self.ventana, text="")  # Label para mostrar lista / Label to display list
        self.mostrar.place(x=50,y=120)
        self.ventana.mainloop()  # Muestra ventana / Run main window loop

    def validarDatos(self):  # Método para validar el dato ingresado / Method to validate input
        val = self.dato.get()  # Obtiene valor de la caja de texto / Get text from entry
        if val != "":  # Verifica que no esté vacío / Check not empty
            self.revisar(val)  # Llama a revisar (actualmente vacía) / Call 'revisar' method (currently empty)
            self.lista.append(val)  # Agrega dato a lista / Add value to list
            self.dato.delete(0,END)  # Borra texto de la entrada / Clear text entry
            self.mostrar.config(text=f'{self.lista}')  # Actualiza label con lista / Update label with list
            #respuesta = self.valid.validarAscii(val)
            #respuesta = self.valid.validarConError(val)
            respuesta = self.valid.validarConString(val)  # Valida con método validarConString / Validate with validarConString
            messagebox.showinfo("Validar Datos",f"{respuesta}")  # Muestra resultado de validación / Show validation result
        else:
            messagebox.showerror("ERROR", "La caja de texto esta vacia.")  # Error si entrada vacía / Error if input empty

    def revisar(self, v):  # Método vacío para posibles revisiones futuras / Empty method for future checks
        pass

if __name__=='__main__':  # Código principal / Main code
    app = Principal()  # Crea instancia de Principal / Create instance of Principal
    app.inicio()  # Llama a método inicio / Call 'inicio' method