"""M = int(input("Ingrese el tamaño de la matriz: "))

C = []
for i in range(M):
    fila = []
    for j in range(M):
        valor = int(input(f"Ingrese dato [{i}][{j}]: "))
        fila.append(valor)
    C.append(fila)

sumas = []
for i in range(1, M):        # i = 1, 2, ..., M-1 (diagonal inferior)
    acu = 0
    for j in range(i, M):    # j avanza por las filas de esa diagonal
        col = j - i          # columna correspondiente
        acu += C[j][col]     # j es fila, col es columna
    sumas.append(acu)

for i in range(len(sumas)):
    print("Los resultados son:", sumas[i],"de la diagonal:", i+1)

OTRA FORMA DE HACERLO con la condicion de fila>columna"""

M=int(input("Ingrese el tamaño de la matriz: "))
matriz=[]
for i in range(M):
    fila=[]
    for j in range(M):
        valor=int(input("Ingrese el valor: "))
        fila.append(valor)
    matriz.append(fila)

suma=[]

for i in range(1,M):#empiezo en la fila 1 porque la fila 0 es parte de la digonal principal, i es la fila y j la columna
    acu=0
    for j in range(M-i):#uso m-i porque la cantidad de elementos de cada diagonal va disminuyendo a medida que avanzo en las filas
        acu+=matriz[i+j][j]#i+j son las filas y j las columnas, por ejemplo en la fila 1, j=0,1,2,3 y i+j=1,2,3,4
    suma.append(acu)
for i in range(len(suma)):
    print("Resultados: ",suma[i],"Columna: ",i+1)