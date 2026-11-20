# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Barcelona", "Madrid", "Buenos Aires", "Sevilla", "Albacete")

print(ciutats[1], ciutats[-2])

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros = (1, 3, 5, 3, 7, 3, 9)
count = numeros.count(3)
print(f"El numero 3 aparece {count} veces")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def ordenar_tupla(tupla):
    return tuple(sorted(tupla))
