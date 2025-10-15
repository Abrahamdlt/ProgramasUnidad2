class validar():  # Clase para distintos tipos de validaciones / Class for various types of validations
    def __init__(self):  # Constructor de la clase / Class constructor
        self.index = 0  # Índice para recorrer cadenas / Index to traverse strings

    def validarAscii(self, valor):  # Valida si es solo números, solo letras o mezcla / Validate if value is numbers, letters, or mixed
        con = 0  # Contador de números / Counter for numbers
        con2 = 0  # Contador de letras / Counter for letters
        for i in valor:  # Recorre cada caracter / Iterate each character
            if ord(i) >= 48 and ord(i) <= 57:  # Si es número ASCII / If ASCII is number
                con += 1  # Incrementa contador de números / Increment number counter
            if (ord(i) >= 65 and ord(i) <= 90) or (ord(i) >= 97 and ord(i) <= 122):  # Si es letra ASCII / If ASCII is letter
                con2 += 1  # Incrementa contador de letras / Increment letter counter
        if con == len(valor):  # Todos los caracteres son números / All characters are numbers
            return "Son numeros"  # Retorna mensaje / Return message
        elif con2 == len(valor):  # Todos los caracteres son letras / All characters are letters
            return "Son letras"  # Retorna mensaje / Return message
        else:  # Mezcla de letras y números / Mixed letters and numbers
            return "Son letras y numeros"  # Retorna mensaje / Return message

    def validarConError(self, valor):  # Valida si es entero, decimal o texto / Validate int, float, or text
        a = 0  # Variable para entero / Variable for integer
        b = 0.0  # Variable para decimal / Variable for float
        try:
            a = int(valor)  # Intenta convertir a entero / Try convert to int
            return "Son numeros"  # Retorna mensaje / Return message
        except ValueError:  # Si falla / If fails
            try:
                b = float(valor)  # Intenta convertir a float / Try convert to float
                return "Son numeros reales o con decimales"  # Retorna mensaje / Return message
            except ValueError:  # Si falla / If fails
                return "Son letras y numeros"  # Retorna mensaje / Return message

    def validarConString(self, valor):  # Valida si el string contiene '@' / Check if string contains '@'
        print(valor)  # Imprime valor / Print value
        if self.index < len(valor):  # Verifica que no se salga del string / Check index within bounds
            if valor[self.index] == '@':  # Si encuentra '@' / If '@' found
                return "Si es un correo"  # Retorna mensaje / Return message
            else:
                if self.index < len(valor):  # Verifica índice nuevamente / Check index again
                    self.index += 1  # Incrementa índice / Increment index
                    self.validarConString(valor)  # Llama recursivamente / Call recursively
                else:
                    return "No es un correo"  # Retorna mensaje si no encuentra '@' / Return message if '@' not found
        else:
            return "No es un correo"  # Retorna mensaje si índice fuera de rango / Return message if index out of range

    # Código comentado alternativo / Alternative commented code
    # if "@" in valor:
    #     return "Si es un correo"
    # else:
    #     return "No es un correo"
