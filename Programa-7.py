from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes
import random  # Importa módulo random para generar números aleatorios / Import random module to generate random numbers

class Principal():  # Clase principal del programa / Main program class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ven = Tk()  # Crea la ventana principal / Create main window
        self.ven.title('Programa 6 con Ventanas GRID')  # Título de la ventana / Window title
        self.ven.geometry('400x170')  # Tamaño de la ventana / Window size
        self.a = 0  # Variable temporal / Temporary variable
        self.b = 0  # Variable temporal / Temporary variable
        self.lista = []  # Lista para almacenar números / List to store numbers
        self.aux1 = 0  # Auxiliar para calcular el mayor / Auxiliary variable for maximum
        self.aux2 = 0  # Auxiliar para calcular el menor / Auxiliary variable for minimum
        self.cont = 0  # Contador para recorrer lista / Counter to iterate list

    def inicio(self):  # Método para crear la interfaz / Method to create UI
        l1 = Label(self.ven, text="Programa 6")  # Etiqueta principal / Main label
        l1.place(x=205, y=1)
        l2 = Label(self.ven, text="Escribe un numero:  ")  # Etiqueta número 1 / Label for first number
        l2.place(x=110, y=40)
        Label(self.ven, text="").place(x=2, y=2)  # Espacio vacío / Empty space
        self.n1 = Entry(self.ven)  # Entrada para primer número / Entry for first number
        self.n1.place(x=110, y=60)
        l3 = Label(self.ven, text="Escribe otro numero:  ")  # Etiqueta número 2 / Label for second number
        l3.place(x=240, y=40)
        Label(self.ven, text="").place(x=4, y=2)  # Espacio vacío / Empty space
        self.n2 = Entry(self.ven)  # Entrada para segundo número / Entry for second number
        self.n2.place(x=240, y=60)
        Button(self.ven, text="Agregar", command=self.agregar).place(x=110, y=90)  # Botón para agregar número aleatorio / Button to add random number
        Button(self.ven, text="Mayor", command=self.mayor).place(x=180, y=90)  # Botón para mostrar mayor / Button to show maximum
        Button(self.ven, text="Menor", command=self.menor).place(x=250, y=90)  # Botón para mostrar menor / Button to show minimum
        Button(self.ven, text="Salir", command=self.salir).place(x=310, y=90)  # Botón salir / Button to exit
        self.listaElementos = Label(self.ven,text="")  # Label para mostrar lista / Label to display list
        self.listaElementos.place(x=8, y=2)
        self.listview = Listbox(self.ven, height=10, width=15, bg='black', activestyle="dotbox", fg="white")  # Listbox para números / Listbox to show numbers
        self.listview.place(x=2,y=4)
        self.ven.mainloop()  # Ejecuta ventana / Run main window loop

    def salir(self):  # Método para cerrar la ventana / Method to close window
        self.ven.destroy()  # Destruye ventana / Destroy window

    def mayor(self):  # Método para calcular el mayor número / Method to find maximum number
        if len(self.lista) > 0:  # Verifica que la lista no esté vacía / Check list is not empty
            if self.aux1 < self.lista[self.cont]:  # Compara elemento actual con auxiliar / Compare current element with auxiliary
                self.aux1 = self.lista[self.cont]  # Actualiza auxiliar / Update auxiliary
            self.cont += 1  # Incrementa contador / Increment counter
            if len(self.lista)-1 < self.cont:  # Si terminó de recorrer lista / If finished iterating list
                print(f'El mayor es {self.aux1}')  # Muestra mayor en consola / Print maximum
                messagebox.showinfo('El mayor es: ', self.aux1)  # Muestra mayor en ventana / Show maximum in window
                self.cont = 0  # Reinicia contador / Reset counter
            else:
                return self.mayor()  # Llama recursivamente / Call recursively
        else:
            messagebox.showerror('ERROR','Lista vacia')  # Mensaje si lista vacía / Show error if list empty

    def menor(self):  # Método para calcular el menor número / Method to find minimum number
        if len(self.lista) > 0:  # Verifica que la lista no esté vacía / Check list is not empty
            for i in self.lista:  # Recorre lista / Iterate list
                if self.aux2 > i:  # Compara con auxiliar / Compare with auxiliary
                    self.aux2 = i  # Actualiza auxiliar / Update auxiliary
            print(f'El menor es {self.aux2}')  # Muestra menor en consola / Print minimum
            messagebox.showinfo('El menor es: ', self.aux2)  # Muestra menor en ventana / Show minimum in window
        else:
            messagebox.showerror('ERROR','Lista vacia')  # Mensaje si lista vacía / Show error if list empty

    def agregar(self):  # Método para agregar número aleatorio / Method to add random number
        try:
            valor = random.randint(1,100)  # Genera número aleatorio entre 1 y 100 / Generate random number between 1 and 100
            self.lista.append(valor)  # Agrega número a la lista / Add number to list
            self.listview.insert(self.listview.size()+1,valor)  # Agrega número al Listbox / Add number to Listbox
            print(self.lista)  # Muestra lista en consola / Print list
            self.aux2 = self.lista[0]  # Inicializa auxiliar menor / Initialize minimum auxiliary
            self.listaElementos.config(text = f'{self.lista}')  # Muestra lista en ventana / Display list in window
        except ValueError:  # Captura error si entrada no es número / Catch error if input not number
            messagebox.showerror("Error","Algun dato no es un numero")  # Muestra error / Show error

if __name__=='__main__':  # Código principal / Main code
    app = Principal()  # Crea instancia de la clase / Create instance of class
    app.inicio()  # Llama al método inicio / Call inicio method
