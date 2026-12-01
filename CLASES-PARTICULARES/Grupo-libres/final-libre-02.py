"""Una empresa debe almacenar sus facturas en una matriz con las siguientes columnas: fecha, tipo de factura (A/B), numero de factura, nombre del cliente y monto. desarrollar
un programa que implemente un menu con las siguientes opciones: 
a) Cargar todas las facturas. (Verificar que no se guarden facturas duplicadas, se controla por numero)
b) cargar una nueva factura, agregando una nueva fila al final (verificar que no exista)
c) Eliminar una factura de la matriz segun el numero de factura indicado por el usuario. si la factura no existe, debe indicarlo por pantalla
d) generar dos matrices nuevas por tipo de factura A y B """

#en python una matriz es una lista de listas, osea la puedo trabajar como una estructura como habiamos visto antes

opc=-1
matriz=[]
facA=[]
facB=[]
while opc!=0:
    print("0, Para salir")
    print ("1, Para cargar las facturas")
    print ("2, Para cargar una nueva factura")
    print("3, Para eliminar una factura ")
    print("4, Para generar matrices por tipo de factura")
    print("5, Mostrar todo")
    opc=int(input("Ingrese una opcion: "))
    match opc:
        case 1:
            fac=input("Desea cargar una factura (Si/No): ").upper()[0]
            while fac=="S":
                fecha=input("Ingrese la fecha(dia/mes/año): ")
                tipo=input("Ingrese el tipo de factura (A/B): ").upper()
                numero=int(input("Ingrese el numero de factura: "))
                nombre=input("Ingrese el nombre del cliente: ")
                monto=float(input("Ingrese el monto: "))
                #verifico que no exista la factura
                existe=False
                i=0
                while existe==False and i < len(matriz):
                    if matriz[i][3]==numero:
                        existe=True
                        print("La factura ya existe, no se puede cargar")
                    i+=1
                if existe==False:
                    matriz.append([nombre,fecha,tipo,numero,monto])
                    print("Factura cargada correctamente")
                fac=input("Desea cargar otra factura (Si/No): ").upper()[0]
        case 2:
            fech=input("Ingrese la fecha: ")
            tip=input("Ingrese el tipo de factura (A/B): ").upper()
            numer=int(input("Ingrese el numero de factura: "))
            nombr=input("Ingrese el nombre del cliente: ")
            mont=float(input("Ingrese el monto: "))
            existe=False
            i=0
            while existe==False and i<len(matriz):
                if matriz[i][3]==numer:
                    existe=True
                    print("La factura ya existe")
                i+=1
            if existe==False:
                matriz.append([nombr,fech,tip,numer,mont])
                print("Se agrego correctamente la factura")
        case 3: 
            num=int(input("Ingrese el numero de la factura a eliminar: "))
            i=0
            b=False
            while i<len(matriz):
                if matriz[i][3]==num:
                    matriz.pop(i)
                    print("La factura con el numero:",num,"Se elimino correctamente")
                    b=True
                else:
                    i+=1
            if b==False:
                print("La factura con el numero:",num,"no existe")
        case 4:
            facA=[]
            facB=[]
            i=0
            while i<len(matriz):
                if matriz[i][2]=="A":
                    facA.append(matriz[i])
                else:
                    facB.append(matriz[i])
                i+=1
            print("Se agregaron",len(facA),"facturas A")
            print("Se agregaron",len(facB),"facturas B")
        case 5:
            for i in range (len(matriz)):
                print("Las facturas son:",matriz[i])
            for i in range(len(facB)):
                print("Las facturas B son:",facB[i])
            for i in range(len(facA)):
                print("Las facturas A son:",facA[i])                
        case _:
            print("Opcion no valida")
            print("ingrese una opcion valida")

