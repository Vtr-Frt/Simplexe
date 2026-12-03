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


    def var_entrante(self) -> int:
        """
        Renvoie l'indice de la colonne pivot.
        """
        indice_max = 0
        max_value = 0

        for i in range(0, len(self.T[len(self.T) - 1])):
            if isinstance(self.T[len(self.T) - 1][i], int) and self.T[len(self.T) - 1][i] > max_value:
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
        self.T[j][0] = i

    def pivot(self, i:int, j:int):
        """
        Effectue la technique du pivot sur le tableau autour de la valeur T[j][i].
        args:
        i : id de la colonne du pivot
        j : id de la ligne du pivot
        """
        pass
        
