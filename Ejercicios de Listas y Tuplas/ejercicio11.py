vectorA = [1, 2, 3]
vectorB = [-1, 0, 2]

producto = 0

for i in range(len(vectorA)):
    producto += vectorA[i] * vectorB[i]

print("El producto escalar es", producto)