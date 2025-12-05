#Mutation within an iteration 
#Wrong code
numeros = [1,2,3]

for n in numeros:
    if n == 2:
        numeros.remove(n)

print(numeros)

#Correct code 
numeros = [1,2,3]
new = []

for n in numeros:
    if n != 2:
        new.append(n)

print(new)
