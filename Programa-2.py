from validaciones import validacion  # Importa la clase validacion desde validaciones / Import validation class from validaciones
val = validacion()  # Crea instancia de validacion / Create instance of validation class

class Principal():  # Clase principal del programa / Main program class
    def __init__(self):  # Constructor de la clase / Class constructor
        self.lista = []  # Lista para almacenar calificaciones / List to store grades
        self.num = 0  # Contador de calificaciones / Counter for grades
        self.a = ""  # Variable temporal para la entrada / Temporary input variable

    def inicio(self):  # Método que solicita calificaciones recursivamente / Method to request grades recursively
        self.a = input('Escribe una calificacion: ')  # Solicita calificación al usuario / Ask user for a grade
        if val.validarNumeros(self.a):  # Valida que la entrada sea un número / Validate that input is a number
            self.num += 1  # Incrementa contador / Increment counter
            self.lista.append(int(self.a))  # Agrega la calificación a la lista / Add grade to list
            if self.num >= 5:  # Si ya se ingresaron 5 calificaciones / If 5 grades have been entered
                print(self.lista)  # Muestra lista de calificaciones / Print list of grades
                print(f'El promedio es: {val.Promedio(self.lista)}')  # Calcula y muestra promedio / Calculate and show average
            else:  # Si faltan más calificaciones / If more grades are needed
                self.inicio()  # Llama recursivamente al método / Call method recursively
        else:  # Si la entrada no es válida / If input is not valid
            print('No es un numero.')  # Mensaje de error / Error message
            self.inicio()  # Vuelve a pedir calificación / Ask for grade again

if __name__=='__main__':  # Código principal que se ejecuta al correr el script / Main code executed when script runs
    app = Principal()  # Crea instancia de la clase Principal / Create instance of Principal class
    app.inicio()  # Llama al método inicio / Call inicio method