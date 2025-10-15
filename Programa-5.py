from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes

class Principal():  # Clase principal del programa / Main program class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ven = Tk()  # Crea la ventana principal / Create main window
        self.ven.title('Programa 5 con ventanas')  # Título de la ventana / Window title
        self.ven.geometry('350x220')  # Tamaño de la ventana / Window size
        self.lista = []  # Lista para guardar promedios individuales / List to store individual averages
        self.inicio()  # Llama al método inicio para construir la interfaz / Call 'inicio' method to build UI

    def promediar(self):  # Método que calcula promedio de 4 números y promedio general / Method to calculate average of 4 numbers and general average
        try:
            a = float(self.n1.get())  # Convierte entrada 1 a float / Convert input 1 to float
            b = float(self.n2.get())  # Convierte entrada 2 a float / Convert input 2 to float
            c = float(self.n3.get())  # Convierte entrada 3 a float / Convert input 3 to float
            d = float(self.n4.get())  # Convierte entrada 4 a float / Convert input 4 to float
            pro = (a+b+c+d) / 4  # Calcula promedio / Calculate average
            self.l6.config(text=str(pro))  # Muestra promedio individual / Display individual average
            self.lista.append(pro)  # Guarda promedio en lista / Save average to list
            self.l7.config(text=str(self.lista))  # Muestra lista de promedios / Display list of averages
            self.n1.delete(0,END)  # Limpia entrada 1 / Clear input 1
            self.n2.delete(0,END)  # Limpia entrada 2 / Clear input 2
            self.n3.delete(0,END)  # Limpia entrada 3 / Clear input 3
            self.n4.delete(0,END)  # Limpia entrada 4 / Clear input 4
            suma = self.sumar()  # Calcula suma de promedios / Calculate sum of averages
            p = suma / len(self.lista)  # Calcula promedio general / Calculate general average
            self.l8.config(text=f'Promedio General: {str(p)}')  # Muestra promedio general / Display general average
        except ValueError:  # Si alguna entrada no es número / If any input is not a number
            messagebox.showerror("ERROR",'Algun dato no es numero.')  # Muestra mensaje de error / Show error message
            self.n1.delete(0,END)  # Limpia entrada 1 / Clear input 1
            self.n2.delete(0,END)  # Limpia entrada 2 / Clear input 2
            self.n3.delete(0,END)  # Limpia entrada 3 / Clear input 3
            self.n4.delete(0,END)  # Limpia entrada 4 / Clear input 4

    def salir(self):  # Método para cerrar la ventana / Method to close the window
        self.ven.destroy()  # Destruye ventana / Destroy window

    def sumar(self):  # Método para sumar los promedios / Method to sum averages
        s = 0  # Inicializa suma / Initialize sum
        for i in self.lista:  # Recorre lista de promedios / Iterate over average list
            s += i  # Suma cada promedio / Add each average
        return s  # Devuelve suma / Return sum

    def inicio(self):  # Método que crea la interfaz / Method to create UI
        l1 = Label(self.ven, text='Escribe un numero').place(y=10,x=20)  # Etiqueta entrada 1 / Label input 1
        self.n1 = Entry(self.ven)  # Entrada 1 / Input 1
        self.n1.place(y=10,x=130)
        l2 = Label(self.ven, text='Escribe un numero').place(y=50,x=20)  # Etiqueta entrada 2 / Label input 2
        self.n2 = Entry(self.ven)  # Entrada 2 / Input 2
        self.n2.place(y=50,x=130)
        l3 = Label(self.ven, text='Escribe un numero').place(y=90,x=20)  # Etiqueta entrada 3 / Label input 3
        self.n3 = Entry(self.ven)  # Entrada 3 / Input 3
        self.n3.place(y=90,x=130)
        l4 = Label(self.ven, text='Escribe un numero').place(y=130,x=20)  # Etiqueta entrada 4 / Label input 4
        self.n4 = Entry(self.ven)  # Entrada 4 / Input 4
        self.n4.place(y=130,x=130)
        l5 = Label(self.ven, text='Promedio:').place(y=150,x=130)  # Etiqueta promedio individual / Label individual average
        self.l6 = Label(self.ven, text='')  # Label para mostrar promedio / Label to display average
        self.l6.place(y=150,x=200)
        Button(self.ven, text='Promedio', command=self.promediar).place(y=50,x=260)  # Botón calcular promedio / Button to calculate average
        Button(self.ven, text='Salir', command=self.salir).place(y=90,x=260)  # Botón salir / Button to exit
        self.l7 = Label(self.ven, text='')  # Label para mostrar lista de promedios / Label to display list of averages
        self.l7.place(y=170,x=130)
        self.l8 = Label(self.ven, text='Promedio general:')  # Label para promedio general / Label for general average
        self.l8.place(y=190,x=130)
        self.ven.mainloop()  # Ejecuta ventana / Run main window loop

if __name__=='__main__':  # Código principal / Main code
    app = Principal()  # Crea instancia de la clase / Create instance of class