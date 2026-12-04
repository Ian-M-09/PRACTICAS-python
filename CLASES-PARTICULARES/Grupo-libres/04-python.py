# listas/vectores: 
"""
def de vector:
Un vector es una estructura de datos lineal y ordenada que almacena una colección de elementos
del mismo tipo, organizados en una sola dimensión. Cada elemento se identifica mediante un índice
entero, que indica su posición dentro del vector.
"""

vec1=[]#vector vacio sin un tamaño
numeros=[1,2,3,4,5]
invertido = numeros[::-1]  #me da vuelta el vector 

#cargar un vector con el tamaño
n=5
for i in range(n):
    dato=input("ingrese el dato: ")
    vec1[i]=dato

# cargar un vector sin el tamaño

opc=input("ingrese no para detener: ")
i=0
while opc!="no":
    dato=input("ingrese dato: ")
    vec1[i]=dato
    i+=1
    opc=input("desea seguir cargando: ")

tam=len(vec1)#me da el tamaño del vector

vec1.sort(key=lambda x:x["edad"])#va a ordenar el vector B por edades de menor a mayor
#vec.sort(key=lambda x:x["edad"],reverse=True)# ordena de mayor a menor 
# Lambda me permite crear funciones anónimas en una sola línea
# En 'lambda x: x["edad"]', 'x' es el diccionario que entra como parámetro, 
# y la función le devuelve el valor de x["edad"] al método sort() para que sepa qué comparar.
# Mostrar el vector completo

arr_seleccion = [64, 25, 12, 22, 11]
n = len(arr_seleccion)

for i in range(n-1):
    for j in range(i+1,n):
        if arr_seleccion[i] > arr_seleccion[j]:
            aux=arr_seleccion[i]
            arr_seleccion[i]=arr_seleccion[j]
            arr_seleccion[j]=aux
print("Ordenado por seleccion:", arr_seleccion)

#ordenamiento por insercion 
n=int(input("ingrese el tamaño del vector:"))
v=[]
v.append(int(input("ingrese el primer numero:")))
for i in range (1,n): 
    v.append(int(input(f"ingrese el numero {i+1}:")))
    aux=v[i]
    j=i-1
    while(j>=0 and aux<v[j]):
        v[j+1]=v[j]
        j=j-1
    v[j+1]=aux
print("ordenado por insercion:",v)

arr_burbuja = [64, 25, 12, 22, 11]
n = len(arr_burbuja)

for i in range(n):
    for j in range(n-1,i,-1):
        if arr_burbuja[j] < arr_burbuja[j-1]:
            aux=arr_burbuja[j]
            arr_burbuja[j]=arr_burbuja[j-1]
            arr_burbuja[j-1]=aux

print("Ordenado por burbuja:", arr_burbuja)

for i in range(len(vec1)):
    print(vec1[i])

vec1.pop(1)#elimino el elemento de la posicion 1 
vec1.append(4)#agregar al final          
vec1.insert(1, 99)#agregar en una posicion sintaxis (posicion,elemento)

#maneras de sacar elementos de una palabra dni etc.
dni=2384712498234
primero_dni=str(dni)[:3]
ultimos_dni=str(dni)[-3:]

#la sitaxis es [inicio:fin]
#si quiero los primeros el iniciio es 0 el fin 3
#si quiero los ultimos el inicio es -3 el fin es len(dni) que no hace falta poner igual que el 0

#BUSQUEDAS

arr_lineal = [64, 25, 12, 22, 11]
objetivo = 22
i=0
while i<len(arr_lineal) and arr_lineal[i]!=objetivo:
    i+=1
if i<len(arr_lineal):
    print(f"Búsqueda lineal: elemento {objetivo} encontrado en el índice {i}")
else:
    print(f"Búsqueda lineal: elemento {objetivo} no encontrado")

# NECESITO EL VECTOR ORDENADO  
arr_binaria = [11, 12, 22, 25, 64] 
objetivo = 12
i=0
n=len(arr_binaria)
med=i+n//2
while i<=n and arr_binaria[med]!=objetivo:
    if arr_binaria[med]<objetivo:
        i=med+1
    else:
        n=med-1
    med=(i+n)//2
if i<=n:
    print(f"Búsqueda binaria: elemento {objetivo} encontrado en el índice {med}")
else:
    print(f"Búsqueda binaria: elemento {objetivo} no encontrado")


#PARCIAL
"""Modelo 4: Sistema de Inventario Deportivo
Enfoque: Ordenamiento inicial utilizando cadenas de texto (alfabético).

Una tienda de deportes organiza su inventario de depósito central:

Cargar un Vector A mediante consulta interactiva (preguntando si desea continuar) con los siguientes datos: Código_Articulo (numérico), Deporte (texto) y Stock (entero).
A medida que se ingresa cada producto, se debe insertar de manera ordenada alfabéticamente por el nombre del Deporte (de la A a la Z) dentro del vector.
Se debe controlar y evitar que se carguen artículos con un Código duplicado.
Generar un Vector B a partir del Vector A. Por cada artículo, el Vector B almacenará el formato "Deporte - ID_Catálogo". El ID_Catálogo se genera automáticamente y se compone de:
Los últimos dos dígitos del Código_Articulo.
La primera y última letra del Deporte (ambas en mayúscula).
El número de Stock multiplicado por 2.
Determinar cuál es el Deporte con el menor stock total acumulado (sumando todos los artículos pertenecientes a un mismo deporte en el Vector A).
"""
A=[]
opc=input("desea seguir cargando? si/no: ")[0].upper()

while opc == "S":
    cda=input("ingrese codigo de articulo ")
    dep=input("ingrese deporte ")
    stock=input("inrese stock del articulo")
    bandera=False
    for i in range(0,len(A),3):
        if A[i]==cda:
            bandera=True
    if bandera==True:
        print("El codigo ya existe")
    else:
        pos=len(A)
        i=1# empieza en 1 porque ahi estan los deportes
        b=False
        while i<len(A) and b==False:
            if dep<A[i]:
                pos=i-1
                b=True
            i+=3
        A.insert(pos,cda)
        A.insert(pos+1,dep)
        A.insert(pos+2,stock)
    opc=input("desea seguir cargando? si/no: ")[0].upper()
    
"""
opc=input("desea seguir cargando? si/no: ")[0].upper()

while opc == "S":
    cda=input("ingrese codigo de articulo ")
    dep=input("ingrese deporte ")
    stock=input("inrese stock del articulo")
    bandera=False
    for i in range(len(A)):
        if A[i]["codigo"]==cda:
        if A[i][0]:
            bandera=True
    if bandera==True:
        print("El codigo ya existe")
    else:
        pos=len(A)
        i=0# empieza en 1 porque ahi estan los deportes
        b=False
        while i<len(A) and b==False:
            if dep<A[i]["nombre"]:
            if dep<A[i][1]
                pos=i
                b=True
            i+=1
    estuctura=[cda,dep,stock]
    A.insert(pos.estructura)
    diccionario={"codigo":cda,"deporte":dep,"Stock":stock}
    A.insert(pos.diccionario)
"""