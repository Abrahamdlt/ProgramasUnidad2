from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes

class Principal():  # Clase principal del programa / Main program class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ven = Tk()  # Crea la ventana principal / Create main window
        self.ven.title('Programa 6 con Ventanas GRID')  # Título de la ventana / Window title
        self.ven.geometry('450x340')  # Tamaño de la ventana / Window size
        self.a = 0  # Variable temporal para primer número / Temporary variable for first number
        self.b = 0  # Variable temporal para segundo número / Temporary variable for second number
        self.lista = []  # Lista para almacenar números / List to store numbers
        self.aux1 = 0  # Auxiliar para calcular el mayor / Auxiliary variable for maximum
        self.aux2 = 0  # Auxiliar para calcular el menor / Auxiliary variable for minimum
        self.cont = 0  # Contador para recorrer lista / Counter to iterate list

    def inicio(self):  # Método para crear la interfaz / Method to create UI
        l1 = Label(self.ven, text="Programa 6")  # Etiqueta principal / Main label
        l1.grid(row=1, column=2)
        l2 = Label(self.ven, text="Escribe un numero:  ")  # Etiqueta número 1 / Label for first number
        l2.grid(row=3, column=1)
        Label(self.ven, text="").grid(row=2, column=2)  # Espacio vacío / Empty space
        self.n1 = Entry(self.ven)  # Entrada para número 1 / Entry for first number
        self.n1.grid(row=3, column=2)
        l3 = Label(self.ven, text="Escribe otro numero:  ")  # Etiqueta número 2 / Label for second number
        l3.grid(row=5, column=1, padx=5, pady=5)
        Label(self.ven, text="").grid(row=4, column=2)  # Espacio vacío / Empty space
        self.n2 = Entry(self.ven)  # Entrada para número 2 / Entry for second number
        self.n2.grid(row=5, column=2)
        b1 = Button(self.ven, text="Agregar", command=self.agregar)  # Botón para agregar números / Button to add numbers
        b1.grid(row=6, column=1, pady=10)
        b2 = Button(self.ven, text="Mayor", command=self.mayor)  # Botón para mostrar el mayor / Button to show maximum
        b2.grid(row=6, column=2)
        b3 = Button(self.ven, text="Menor", command=self.menor)  # Botón para mostrar el menor / Button to show minimum
        b3.grid(row=6, column=3, padx=10)
        b4 = Button(self.ven, text="Salir", command=self.salir)  # Botón para cerrar la ventana / Button to exit
        b4.grid(row=6, column=4, padx=25)
        self.listaElementos = Label(self.ven, text="")  # Label para mostrar lista / Label to display list
        self.listaElementos.grid(row=8, column=2)
        self.listview = Listbox(self.ven, height=10, width=15, bg='black', activestyle="dotbox", fg="white")  # Listbox para números / Listbox to show numbers
        self.listview.grid(row=2, column=4)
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

    def agregar(self):  # Método para agregar números a la lista y Listbox / Method to add numbers to list and Listbox
        try:
            self.a = int(self.n1.get())  # Convierte entrada 1 a entero / Convert input 1 to int
            self.lista.append(self.a)  # Agrega a lista / Add to list
            self.listview.insert(self.listview.size()+1,self.a)  # Agrega a Listbox / Add to Listbox
            self.n1.delete(0,END)  # Limpia entrada 1 / Clear input 1
            self.b = int(self.n2.get())  # Convierte entrada 2 a entero / Convert input 2 to int
            self.listview.insert(self.listview.size()+1,self.b)  # Agrega a Listbox / Add to Listbox
            self.lista.append(self.b)  # Agrega a lista / Add to list
            self.n2.delete(0,END)  # Limpia entrada 2 / Clear input 2
            print(self.lista)  # Muestra lista en consola / Print list
            self.aux2 = self.lista[0]  # Inicializa auxiliar menor / Initialize minimum auxiliary
            self.listaElementos.config(text = f'{self.lista}')  # Muestra lista en ventana / Display list in window
        except ValueError:  # Captura error si entrada no es número / Catch error if input not number
            messagebox.showerror("Error","Algun dato no es un numero")  # Muestra error / Show error

if __name__=='__main__':  # Código principal / Main code
    app = Principal()  # Crea instancia de la clase / Create instance of class
    app.inicio()  # Llama al método inicio / Call inicio method
