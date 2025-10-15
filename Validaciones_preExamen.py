class validar_preex():  # Clase para validar minusculas, mayusculas y numeros / Class to validate lowercase, uppercase, and numbers
    def __init__(self):  # Constructor / Constructor
        self.con = 0  # Contador para recorrer cadena / Counter to traverse string

    def validarMin(self, minus):  # Valida que toda la cadena sea minusculas / Validate all lowercase
        if len(minus) == 0:  # Verifica si cadena está vacía / Check if string is empty
            return False  # Retorna False si está vacía / Return False if empty
        if self.con >= len(minus):  # Verifica si ya se recorrió toda la cadena / Check if reached end of string
            self.con = 0  # Reinicia contador / Reset counter
            return True  # Retorna True si toda la cadena es minuscula / Return True if all lowercase
        if ord(minus[self.con]) >= 97 and ord(minus[self.con]) <= 122:  # Verifica ASCII de minuscula / Check ASCII for lowercase
            self.con += 1  # Incrementa contador / Increment counter
            return self.validarMin(minus)  # Llama recursivamente / Call recursively
        else:
            self.con = 0  # Reinicia contador si falla / Reset counter if fails
            return False  # Retorna False si no es minuscula / Return False if not lowercase

    def validarMay(self, mayus):  # Valida que toda la cadena sea mayusculas / Validate all uppercase
        if len(mayus) == 0:  # Verifica si cadena está vacía / Check if string is empty
            return False  # Retorna False si está vacía / Return False if empty
        if self.con >= len(mayus):  # Verifica si ya se recorrió toda la cadena / Check if reached end of string
            self.con = 0  # Reinicia contador / Reset counter
            return True  # Retorna True si toda la cadena es mayuscula / Return True if all uppercase
        if ord(mayus[self.con]) >= 65 and ord(mayus[self.con]) <= 90:  # Verifica ASCII de mayuscula / Check ASCII for uppercase
            self.con += 1  # Incrementa contador / Increment counter
            return self.validarMay(mayus)  # Llama recursivamente / Call recursively
        else:
            self.con = 0  # Reinicia contador si falla / Reset counter if fails
            return False  # Retorna False si no es mayuscula / Return False if not uppercase

    def validarNum(self, numer):  # Valida que toda la cadena sea numeros / Validate all digits
        if len(numer) == 0:  # Verifica si cadena está vacía / Check if string is empty
            return False  # Retorna False si está vacía / Return False if empty
        if self.con >= len(numer):  # Verifica si ya se recorrió toda la cadena / Check if reached end of string
            self.con = 0  # Reinicia contador / Reset counter
            return True  # Retorna True si toda la cadena es numero / Return True if all digits
        if ord(numer[self.con]) >= 48 and ord(numer[self.con]) <= 57:  # Verifica ASCII de numero / Check ASCII for digit
            self.con += 1  # Incrementa contador / Increment counter
            return self.validarNum(numer)  # Llama recursivamente / Call recursively
        else:
            self.con = 0  # Reinicia contador si falla / Reset counter if fails
            return False  # Retorna False si no es numero / Return False if not digit
