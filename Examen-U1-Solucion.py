''' Hacer un programa que lea nombre y 3 calificaciones que se agregaran con las siguientes resgtricciones

Las calificaciones se agregaran en orden descendente, una vez realizado esto mostrara una pregunta si desea otra persona
si la respuesta es si, la primer lista se agregara a otra lista que contenga los 4 datos, para agregar a otra persona '''

from tkinter import *  # Importa Tkinter (interfaz gráfica) / Import Tkinter (GUI)
from tkinter import messagebox  # Importa cuadros de mensaje / Import message boxes

class ventana():  # Define la clase principal de la ventana / Define the main window class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.ven = Tk()  # Crea la ventana principal / Create the main window
        self.ven.geometry('200x325')  # Define el tamaño de la ventana / Set the window size
        self.inicio()  # Llama al método inicio para construir los widgets / Call the 'inicio' method to build widgets

    def inicio(self):  # Método para crear los widgets iniciales / Method to create initial widgets
        self.lista1 = []  # Lista donde se guardarán nombre y calificaciones temporalmente / List to temporarily store name and grades
        Label(self.ven,text='Escribe un nombre').pack(pady=10)  # Etiqueta para pedir nombre / Label to ask for name
        self.nom = Entry(self.ven)  # Entrada de texto para el nombre / Text entry for the name
        self.nom.pack(pady=3)
        Label(self.ven,text='Escribe una calificacion').pack(pady=10)  # Etiqueta para la primera calificación / Label for the first grade
        self.c1 = Entry(self.ven)  # Entrada de texto para la primera calificación / Text entry for the first grade
        self.c1.pack(pady=3)
        Label(self.ven,text='Escribe otra calificacion').pack(pady=10)  # Etiqueta para la segunda calificación / Label for the second grade
        self.c2 = Entry(self.ven)  # Entrada de texto para la segunda calificación / Text entry for the second grade
        self.c2.pack(pady=3)
        Label(self.ven,text='Escribe otra calificacion').pack(pady=10)  # Etiqueta para la tercera calificación / Label for the third grade
        self.c3 = Entry(self.ven)  # Entrada de texto para la tercera calificación / Text entry for the third grade
        self.c3.pack(pady=3)
        Button(self.ven, text='Agregar', command=self.ordenar).pack(pady=10)  # Botón para agregar y ordenar las calificaciones / Button to add and sort grades
        self.ven.mainloop()  # Ejecuta el loop principal de la ventana / Run the main window loop

    def ordenar(self):  # Método para ordenar las calificaciones y agregarlas a lista2 / Method to sort grades and add them to lista2
        try:
            if int(self.c1.get()) > int(self.c2.get()):  # Compara si la primera calificación es mayor que la segunda / Check if first grade is greater than second
                if int(self.c1.get()) > int(self.c3.get()):  # Compara si la primera calificación es mayor que la tercera / Check if first grade is greater than third
                    print(f'Mayor: {self.c1.get()}')  # Imprime la calificación mayor / Print the highest grade
                    self.lista1.append(self.nom.get())  # Agrega el nombre a la lista temporal / Add name to temporary list
                    self.lista1.append(self.c1.get())  # Agrega la calificación mayor / Add the highest grade
                    if int(self.c2.get()) > int(self.c3.get()):  # Compara la segunda y tercera calificación / Compare second and third grade
                        print(f'Medio: {self.c2.get()}')  # Imprime la calificación media / Print middle grade
                        print(f'Menor: {self.c3.get()}')  # Imprime la calificación menor / Print lowest grade
                        self.lista1.append(self.c2.get())  # Agrega la calificación media / Add middle grade
                        self.lista1.append(self.c3.get())  # Agrega la calificación menor / Add lowest grade
                        lista2.append(self.lista1)  # Agrega la lista temporal a la lista principal / Add temporary list to main list
                    else:
                        print(f'Medio: {self.c3.get()}')  # Imprime la calificación media / Print middle grade
                        print(f'Menor: {self.c2.get()}')  # Imprime la calificación menor / Print lowest grade
                        self.lista1.append(self.c3.get())  # Agrega la calificación media / Add middle grade
                        self.lista1.append(self.c2.get())  # Agrega la calificación menor / Add lowest grade
                        lista2.append(self.lista1)  # Guarda lista / Save list
                else:
                    print(f'Medio: {self.c1.get()}')  # Imprime la calificación media / Print middle grade
                    print(f'Mayor: {self.c3.get()}')  # Imprime la calificación mayor / Print highest grade
                    print(f'Menor: {self.c2.get()}')  # Imprime la calificación menor / Print lowest grade
                    self.lista1.append(self.nom.get())  # Agrega nombre / Add name
                    self.lista1.append(self.c3.get())  # Agrega mayor / Add highest
                    self.lista1.append(self.c1.get())  # Agrega medio / Add middle
                    self.lista1.append(self.c2.get())  # Agrega menor / Add lowest
                    lista2.append(self.lista1)  # Guarda lista / Save list
            else:
                if int(self.c2.get()) > int(self.c3.get()):  # Compara segunda con tercera / Compare second with third
                    print(f'Mayor: {self.c2.get()}')  # Imprime la mayor / Print highest
                    self.lista1.append(self.nom.get())  # Agrega nombre / Add name
                    self.lista1.append(self.c2.get())  # Agrega mayor / Add highest
                    if int(self.c1.get()) > int(self.c3.get()):  # Compara primera con tercera / Compare first with third
                        print(f'Medio: {self.c1.get()}')  # Imprime media / Print middle
                        print(f'Menor: {self.c3.get()}')  # Imprime menor / Print lowest
                        self.lista1.append(self.c1.get())  # Agrega media / Add middle
                        self.lista1.append(self.c3.get())  # Agrega menor / Add lowest
                        lista2.append(self.lista1)  # Guarda lista / Save list
                    else:
                        print(f'Medio: {self.c3.get()}')  # Imprime media / Print middle
                        print(f'Menor: {self.c1.get()}')  # Imprime menor / Print lowest
                        self.lista1.append(self.c3.get())  # Agrega media / Add middle
                        self.lista1.append(self.c1.get())  # Agrega menor / Add lowest
                        lista2.append(self.lista1)  # Guarda lista / Save list
                else:
                    print(f'Medio: {self.c2.get()}')  # Imprime media / Print middle
                    print(f'Mayor: {self.c3.get()}')  # Imprime mayor / Print highest
                    print(f'Menor: {self.c1.get()}')  # Imprime menor / Print lowest
                    self.lista1.append(self.nom.get())  # Agrega nombre / Add name
                    self.lista1.append(self.c3.get())  # Agrega mayor / Add highest
                    self.lista1.append(self.c2.get())  # Agrega media / Add middle
                    self.lista1.append(self.c1.get())  # Agrega menor / Add lowest
                    lista2.append(self.lista1)  # Guarda lista / Save list
        except ValueError:  # Si hay error al convertir datos a entero / If conversion fails
            messagebox.showerror('Error','Introduce datos.')  # Muestra error / Show error

lista2 = []  # Lista principal donde se guardan todos los registros / Main list to store all records

if __name__=='__main__':  # Código que se ejecuta si se corre el script directamente / Code executed if script is run directly
    while(True):  # Bucle para ingresar múltiples personas / Loop to input multiple people
        ventana()  # Crea ventana / Create window
        respuesta = messagebox.askyesno("Confirmar", "¿Deseas otro ingrerso?")  # Pregunta si desea ingresar otra persona / Ask if user wants to add another person
        if respuesta:  # Si responde sí / If yes
            pass
        else:  # Si responde no / If no
            messagebox.showinfo('Registros',lista2)  # Muestra todos los registros / Show all records
            break  # Termina bucle / End loop
