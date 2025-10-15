class validacion():  # Clase para validaciones y cálculo de promedio / Class for validations and average calculation
    def __init__(self):  # Constructor de la clase / Class constructor
        self.suma = 0  # Variable para almacenar la suma / Variable to store sum
        self.promedio = 0.0  # Variable para almacenar promedio / Variable to store average

    def validarNumeros(self, valor):  # Método para validar si es número / Method to check if value is a number
        if valor.isdigit():  # Verifica si todos los caracteres son dígitos / Check if all characters are digits
            return True  # Retorna True si es número / Return True if it's a number
        else:
            return False  # Retorna False si no es número / Return False if not a number

    def Promedio(self, lista):  # Método para calcular promedio de una lista / Method to calculate average of a list
        for i in lista:  # Recorre cada elemento de la lista / Iterate each element in the list
            self.suma += i  # Suma los elementos / Add element to sum
        self.promedio = self.suma / len(lista)  # Calcula promedio / Calculate average
        return self.promedio  # Retorna promedio / Return average
