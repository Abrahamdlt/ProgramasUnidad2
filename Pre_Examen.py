'''
Hacer un programa que mediante una ventana en TKInter, realice lo siguiente: 

1 - La ventana deve contener 3 cajas de texto, y dos botones.
2 - El programa validara que en la primer caja de texto solo permita letras minusculas
    en la segunda caja solo letras mayusculas, y en la 3 solo numeros, dicha validacion
    lo realizara el primer boton, si algun dato es incorrecto, mostrara un mensaje de
    error y se borrara la caja de texto
3 - Unicamente cuando las 3 cajas de texto tengan informacion y esten validadas, se
    concatenaran y se agregaran a una lista visual (listBox), y en una etiqueta se
    mostrara el numero de elementos de la lista.
'''

from tkinter import *  # Importa Tkinter / Import Tkinter
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes
from Validaciones_preExamen import validar_preex  # Importa clase de validación / Import validation class

class Principal():  # Clase principal / Main class
    def __init__(self):  # Constructor / Constructor
        self.ventana = Tk()  # Crea ventana principal / Create main window
        self.ventana.title('Pre-Examen')  # Título de ventana / Window title
        self.ventana.geometry('500x210')  # Tamaño de ventana / Window size
        self.lista = []  # Lista para almacenar datos / List to store data
        self.vali = validar_preex()  # Instancia de clase de validación / Instance of validation class
        self.cont = 0  # Contador de elementos / Element counter

    def inicio(self):  # Método para crear la interfaz / Method to create UI
        # Labels
        Label(self.ventana, text="Minusculas").place(x=28, y=2)  # Etiqueta minusculas / Label for lowercase
        Label(self.ventana, text="Mayusculas").place(x=125, y=2)  # Etiqueta mayusculas / Label for uppercase
        Label(self.ventana, text="Numeros").place(x=230, y=2)  # Etiqueta numeros / Label for numbers
        Label(self.ventana, text="Cantidad de elementos:").place(x=95, y=100)  # Etiqueta contador / Label for count
        self.cantidadElementos = Label(self.ventana, text="0")  # Label para mostrar contador / Label to display count
        self.cantidadElementos.place(x=155, y=120)

        # Cajas de texto / Entry boxes
        self.min = Entry(self.ventana)  # Caja minusculas / Lowercase entry
        self.min.place(x=20, y=30, width=80)
        self.may = Entry(self.ventana)  # Caja mayusculas / Uppercase entry
        self.may.place(x=120, y=30, width=80)
        self.num = Entry(self.ventana)  # Caja numeros / Numbers entry
        self.num.place(x=220, y=30, width=80)

        # Botones / Buttons
        btnValidar = Button(self.ventana, text= "Validar", command=self.validar)  # Botón validar / Validate button
        btnValidar.place(x=70, y=60, width=80)
        btnAgregar = Button(self.ventana, text= "Agregar", command=self.agregar)  # Botón agregar / Add button
        btnAgregar.place(x=170, y=60, width=80)
        btnSalir = Button(self.ventana, text= "Salir", command=self.salir)  # Botón salir / Exit button
        btnSalir.place(x=120, y=150, width=80, height=40)

        # ListView / List display
        self.listview = Listbox(self.ventana, height=12, width=30, bg='white', activestyle="dotbox", fg="black")  # Lista de elementos / List of elements
        self.listview.place(x=310,y=2)

        # mainloop
        self.ventana.mainloop()  # Muestra ventana / Show window

    def validar(self):  # Método para validar entradas / Method to validate entries
        # Declaraciones / Declarations
        self.minus = self.min.get()  # Obtiene valor minusculas / Get lowercase value
        self.mayus = self.may.get()  # Obtiene valor mayusculas / Get uppercase value
        self.numer = self.num.get()  # Obtiene valor numeros / Get number value

        # Minusculas
        if self.vali.validarMin(self.minus):  # Valida minusculas / Validate lowercase
            pass
        else:
            messagebox.showerror("Error", "En minusculas no hay solo minusculas\no esta vacio.")  # Error / Error
            self.min.delete(0,END)  # Limpia caja / Clear entry

        # Mayusculas
        if self.vali.validarMay(self.mayus):  # Valida mayusculas / Validate uppercase
            pass
        else:
            messagebox.showerror("Error", "En mayusculas no hay solo mayusculas\no esta vacio.")  # Error / Error
            self.may.delete(0,END)  # Limpia caja / Clear entry

        # Numeros
        if self.vali.validarNum(self.numer):  # Valida numeros / Validate numbers
            pass
        else:
            messagebox.showerror("Error", "En numeros no hay solo numeros\no esta vacio.")  # Error / Error
            self.num.delete(0,END)  # Limpia caja / Clear entry

    def agregar(self):  # Método para agregar datos a la lista / Method to add data to list
        if self.min.get() == "" or self.may.get() == "" or self.num.get() == "":  # Verifica cajas vacías / Check empty entries
            messagebox.showerror("Error","Alguna caja de texto esta vacia o vacias.")  # Error / Error
        else:
            self.lista.append(self.min.get() + "_" + self.may.get() + "_" + self.num.get())  # Agrega concatenando valores / Add concatenated values
            self.cont += 1  # Incrementa contador / Increment counter
            self.min.delete(0,END)  # Limpia minusculas / Clear lowercase entry
            self.may.delete(0,END)  # Limpia mayusculas / Clear uppercase entry
            self.num.delete(0,END)  # Limpia numeros / Clear number entry
            self.cantidadElementos.config(text=self.cont)  # Actualiza contador / Update counter
            self.listview.delete(0, END)  # Limpia lista visual / Clear list view
            self.listview.insert(END, *self.lista)  # Inserta lista completa / Insert full list

    def salir(self):  # Método para cerrar ventana / Method to close window
        self.ventana.destroy()  # Cierra ventana / Destroy window

if __name__=='__main__':  # Código principal / Main code
    app = Principal()  # Crea instancia / Create instance
    app.inicio()  # Llama método inicio / Call 'inicio' method