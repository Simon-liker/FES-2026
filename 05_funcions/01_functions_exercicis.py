###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacion="Hola"):
    print(salutacion, nom)
    
saludar_a("Simón")
saludar_a("Simon", "Buenos dias")

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(n):
    if (n % 2 == 0):
        return True
    else: return False
    
# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    suma = 0
    for i in numeros:
        suma += i
    
    return suma / len(numeros)

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    suma = 0
    for n in args:
        suma += n
        
    return suma

print(sumar_tot(1,2))
print(sumar_tot(1,2,3,4,5))
print(sumar_tot(1,2,3,4,5,6,7,8,9,10))

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit=10):
    for i in range(0, limit+1):
        print(f"{numero} * {i} = {numero*i}")

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    for clau, valor in kwargs.items():
        print (f"{clau}, {valor}")

# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def factorial (n):
    i = 1
    while (i <= n ):
        factorial *= i
        
    return factorial

def maxim_llista(llista):
    max = 0
    for i in llista:
        if i > max: max = i
        
    return max

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

def comptar_vocals(txt):
    vocals = "aeiouàèéíòóúïü"
    count = 0
    for l in txt.lower():
        if (l in vocals): count += 1
        
    return count

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def min_i_max(numeros):
    min, max = 0
    for n in numeros:
        if n < min: min = n
        elif n > max: max = n
    
    return min, max

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_palindrom(txt):
    txt_lower = txt.lower()
    return txt_lower == txt_lower[::-1]