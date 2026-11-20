###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacio="Hola"):
    print(salutacio, nom)
    
saludar_a("Simon")
saludar_a

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(numero):
    if (numero % 2 == 0):
        return True
    else: return False

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    
    for n in numeros:
        suma += n
    
    return suma / len(numeros)


# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    
    suma = 0
    for n in args:
        suma += n
    return suma

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().


def taula_multiplicar(numero, limit=10):
    
    for i in range(0, limit+1):
        print(f"{i} * {numero} = {i*numero}")

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print(f"{clau}, {valor}")
    

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

#Factorial

def factorial(n):
    
    factorial = 1
    for i in range(1, n+1):
        factorial *= i
        
    return factorial
        
#Maximo

def maxim(llista):
    max = 0
    for i in range(0, len(llista)):
        if llista[i] > max:
            max = llista[i]
            
    return max
