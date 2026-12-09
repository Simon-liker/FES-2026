# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.

ciutats = ("Buenos Aires", "Barcelona", "Madrid", "Nueva York", "Sevilla")

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

numeros = (5, 3, 1, 2, 3, 7, 7)
print(f"El número 3 aparece un total de {numeros.count(3)} veces")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def ordenar_tupla(tupla):
    return tuple(tupla.sorted())