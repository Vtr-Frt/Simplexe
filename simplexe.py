from fractions import Fraction

class Simplexe:

    def __init__(self, A, z, d):
        self.A = A
        self.z = z
        self.d = d

        # On crée des listes vides [] (ou list()) et non le type list
        self.T = [[]]
        
        columnNumber = len(A[0]) + len(A) + 2
        
        
        self.T[0].append("")
        for i in range(1, columnNumber - 1):
            self.T[0].append(i)
        self.T[0].append("")

        for i in range(0, len(A)):
            x = []
            
            x.append(self.T[0][len(self.T[0]) - 1 - len(A) + i])
            
            for j in A[i]:
                x.append(j)
            
            for j in range(len(A)):
                if j == i:
                    x.append(1)
                else:
                    x.append(0)
            
            x.append(self.d[i])
            
            self.T.append(x)

        self.T.append([""] + z + [0 for i in range(len(A) + 1)]) 

    def printT(self) -> None:
        """
        Affiche le tableau de manière plus lisible.
        """
        for ligne in self.T:
            print(" ".join(f"{str(val):>4}" for val in ligne))
        print("___")

    def var_entrante(self) -> int:
        """
        Renvoie l'indice de la colonne pivot.
        """
        indice_max = 0
        max_value = 0

        for i in range(0, len(self.T[len(self.T) - 1])):
            if isinstance(self.T[len(self.T) - 1][i], (float, int, Fraction)) and self.T[len(self.T) - 1][i] > max_value:
                indice_max = i
                max_value = self.T[len(self.T) - 1][i]
        return indice_max


    def ligne_limitante(self, i:int) -> int:
        """
        Renvoi l'indice de la ligne pivot.
        Arg :
        i : indice de la colonne du pivot
        """
        j = 0
        ratio_min = float('inf')
        ratio = 0

        for x in range(1, len(self.T) - 1):

            if self.T[x][i] <= 0:
                continue

            ratio = self.T[x][len(self.T[x]) - 1]/self.T[x][i]

            if ratio < ratio_min:

                ratio_min = ratio
                j = x

        return j

    def echange(self, i: int, j: int) -> None:
        """
        Echange le nom de la ligne avec celle de la colonne du pivot
        args :
        i : id de la colonne du pivot
        j : id de la ligne du pivot
        """
        print(self.T[j][0], " <-> ", self.T[0][i])
        self.T[j][0] = i

    def arret_simplexe(self) -> bool:
        """
        Fonction permettant l'arrêt du Simplexe.
        Renvoit:
        True -> tous les coefs de la dernière ligne sont négatifs ou nul
        False -> il reste au moins un coef positif dans la dernière ligne
        """
        lastLigne = len(self.T) - 1

        for j in range(1, len(self.T[lastLigne]) - 1):

            if self.T[lastLigne][j] > 0:
                return False
            
        return True
            
    def pivot(self, i:int, j:int):
        """
        Effectue la technique du pivot sur le tableau autour de la valeur T[j][i].
        args:
        i : id de la colonne du pivot
        j : id de la ligne du pivot
        """
        pivot = Fraction(self.T[j][i])
        ligneCompleted = [j]

        for x in range(1, len(self.T[j])):
            self.T[j][x] /= pivot

        for y in range(1, len(self.T)):

            if y in ligneCompleted:
                continue

            c = self.T[y][i]
            for x in range(1, len(self.T[y])):
                self.T[y][x] = self.T[y][x] - self.T[j][x] * c

            ligneCompleted.append(y)

    def solution(self):
        """
        Renvoi la valeur maximal de Z et les valeurs des variables de bases.
        Return :
        [Z, x1, x2, x3, ..., xn]
        """
        results = []

        Z = abs(self.T[len(self.T) - 1][len(self.T[0]) - 1])
        results.append(Z)

        for i in range(1, len(self.A[0]) + 1):

            value = 0

            for ligne in range(1, len(self.T) - 1):

                if self.T[0][i] == self.T[ligne][0]:

                    value = self.T[ligne][len(self.T[ligne]) - 1]
                    continue

            results.append(value)

        return results