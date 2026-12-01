#repaso varible simple
"""
a una fiestra asisteieron personas de diferentes edades y sexos.
cotruir un algoritmo dadas las edades y sexos de las personas
calcular:
1)cant de personas que asistieron a la fiesta
2) cant de hombres y mujeres
3) promedio de edades por sexo
4) la edad de la pesona mas joven que asistio
5) ingresar datos hasta que una edad sea 0
"""
edad_M=0
edad_H=0
men=120
cant_M=0
cant_H=0
edad=int(input("Ingresar edad: "))
while edad>0:
    sexo=str(input("Ingrese el sexo de la persona(Hombre/Mujer): ")).upper()[0]
    if sexo=="H":
        cant_H=cant_H+1
        edad_H=edad_H+edad
    else:
        cant_M=cant_M+1
        edad_M=edad_M+edad
    if edad<men:
        men=edad
    edad=int(input("Ingrese una nueva edad: "))
Cp=cant_H+cant_M
print("la cantidad de pesonas es: ",Cp)
prom_H=edad_H//cant_H
prom_M=edad_M//cant_M
print("El promedio de hombres fue:",prom_H," El de mujeres fue:",prom_M)
