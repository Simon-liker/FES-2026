###
# EXERCICIS (while)
###

# Exercici 1: Compte enrere
# Imprimeix els números del 10 a l'1 fent servir un bucle while.

i = 0

while(i <= 10):
    print(i)
    i+=1

# Exercici 2: Suma de números parells (while)
# Calcula la suma dels números parells entre 1 i 20 (inclosos) fent servir un bucle while.

count = 0
i = 1

while (i <= 20):
    if i % 2 == 0:
        count+=i

# Exercici 3: Factorial d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Calcula el seu factorial fent servir un bucle while.
# El factorial d'un número enter positiu és el producte de tots els números de l'1 fins a aquest número. Per exemple, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.

n = int(input("Introduzca un numero entero positivo: "))
f = 1

while(n > 0):
    f = f*n
    n-=1

# Exercici 4: Validació de contrasenya
# Demana a l'usuari que introdueixi una contrasenya.
# La contrasenya ha de tenir almenys 8 caràcters.
# Fes servir un bucle while per continuar demanant la contrasenya fins que compleixi els requisits.
# Si la contrasenya és vàlida, imprimeix "Contrasenya vàlida".

c = ""

while(len(c) <= 8):
    c = input("Introduzca una contraseña de al menos 8 caracteres: ")


print("Contraseña válida")

# Exercici 5: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle while.

n = float(input("Introduzca un número: "))
i = 0

while (i <= 10):
    print(n*i)
    i+=1
    
# Exercici 6: Números primers fins a N
# Demana a l'usuari que introdueixi un número enter positiu N.
# Imprimeix tots els números primers menors o iguals que N fent servir un bucle while.
# Un número és primer si només és divisible per 1 i per ell mateix.

n = int(input("Introduzca un numero entero positivo: "))
i = 0
j = 0

while(i <= n):
    
    primo = True
    
    while(j < i):
        if (j != 1 and i % j == 0):
            primo = False
            
    if (primo):
        print(i)