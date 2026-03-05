nota_maxima= 5.0
nota_minima= 3.5
suma_promedio=0
numero_estudiante=int(input("cuantos estudiantes deseas ingresar:")) 
for i in range(numero_estudiante):
    nombre= input("ingresa el nombre del estudiante: ")
    nota1=float (input("ingresa la primera nota del estudiante: "))
    nota2=float (input("ingresa la segunda nota del estudiante: "))
    nota3=float (input("ingresa la tercera nota del estudiante: "))
    promedio= (nota1 + nota2 + nota3) / 3


    if nota1 > nota_maxima or nota2 > nota_maxima or nota3 > nota_maxima:
        print("Error: Las notas no pueden ser mayores a", nota_maxima)
    elif nota1 < 0 or nota2 < 0 or nota3 < 0 :
        print("Error: Las notas no pueden ser menores a 0")
    else:
          suma_promedio += promedio
    if promedio >= nota_minima:
        print("El estudiante", nombre, "ha aprobado con un promedio de", promedio)
    else:
        print("El estudiante", nombre, "no ha aprobado. Su promedio es de", promedio)
    
    
    promedio_grupal= suma_promedio/ numero_estudiante    
if promedio_grupal >= nota_minima:
        print(f"el promedio de este grupo es :{promedio_grupal} este grupo esta aprobado.")
elif promedio_grupal<nota_minima:
        print(f"el promedio grupal de este grupo es :{promedio_grupal} este grupo necesita refuerzo.")
else:
        print("")