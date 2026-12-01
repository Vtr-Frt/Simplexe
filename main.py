from simplexe import Simplexe as Simplexe

A = [[2,4,5,7], [1,1,2,2], [1,2,3,3]]
z=[7,9,18,17]
d=[42,17,24]

s1 = Simplexe(A, z, d)
x = s1.var_entrante()