from simplexe import Simplexe

# Initialisation des valeurs
A = [[2,4,5,7], [1,1,2,2], [1,2,3,3]]
z=[7,9,18,17]
d=[42,17,24]

# Initialiation de la classe Simplexe
s1 = Simplexe(A, z, d)
s1.printT()

# Calcule des coordonnés du pivot
x = s1.var_entrante()
y = s1.ligne_limitante(x)

# Echange du nom de la colonne du pivot avec celle de la ligne du pivot
s1.echange(x, y)
s1.printT()

# Calcule du pivot 1 itération
s1.pivot(x, y)
s1.printT()

# Calcule du pivot * itération
while not s1.arret_simplexe():

    x = s1.var_entrante()
    y = s1.ligne_limitante(x)

    s1.echange(x, y)

    s1.pivot(x, y)

    s1.printT()

# Résultats
results = s1.solution()

print(results)