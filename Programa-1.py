def inicio():  # Función que pide calificaciones recursivamente / Function that asks for grades recursively
    global num  # Usamos la variable global num / Use the global variable num
    a = int(input('Escribe una calificacion: '))  # Pide una calificación al usuario / Ask user for a grade
    num += 1  # Incrementa el contador / Increment the counter
    lista.append(a)  # Agrega la calificación a la lista / Add the grade to the list
    if num >= 5:  # Si ya se ingresaron 5 calificaciones / If 5 grades have been entered
        print(lista)  # Muestra la lista completa / Print the complete list
    else:  # Si faltan más calificaciones / If more grades are needed
        return inicio()  # Llama a la función de nuevo / Call the function again recursively

lista = []  # Lista donde se guardan las calificaciones / List to store grades
global num  # Declaramos num como global / Declare num as global
num = 0  # Contador inicial / Initial counter

if __name__=='__main__':  # Código principal / Main code
    inicio()  # Llama a la función inicio / Call the inicio function
