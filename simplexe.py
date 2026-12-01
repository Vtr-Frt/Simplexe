class Simplexe:

    def __init__(self, A, z, d):
        self.A = A
        self.z = z
        self.d = d

        # On crée des listes vides [] (ou list()) et non le type list
        self.T = [[] for _ in range(len(A) + 2)]
        
        columnNumber = len(A[0]) + len(A) + 2
        
        
        self.T[0].append("")
        for i in range(1, columnNumber - 1):
            self.T[0].append(i)
        self.T[0].append("")

        for i in range(len(A)):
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
            self.T[i + 1].append(x)

        self.T[len(self.T) - 1] = [""] + z + [0 for i in range(len(A) + 1)]


    def var_entrante(self):
        indice_max = 0
        max_value = 0

        for i in range(0, len(self.T[len(self.T) - 1])):
            if isinstance(self.T[len(self.T) - 1][i], int) and self.T[len(self.T) - 1][i] > max_value:
                indice_max = i
                max_value = self.T[len(self.T) - 1][i]
        return indice_max


    #def ligne_limitante(self):

        
