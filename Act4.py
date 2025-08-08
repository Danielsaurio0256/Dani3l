# -----------------------------------------------
"""
Actividad 1: Número positivo, negativo o cero.
Solicita al usuario un número entero y determina si es 
positivo, negativo o igual a cero.
"""
numero = int(input("Actividad 1 - Ingrese un número entero: "))

if numero > 0:
    print("El número es positivo")
elif numero < 0:
    print("El número es negativo")
else:
    print("El número es cero")

# -----------------------------------------------
"""
Actividad 2: Número par o impar.
Solicita un número entero al usuario y determina si es par o impar.
"""
numero = int(input("\nActividad 2 - Ingrese otro número entero: "))

if numero % 2 == 0:
    print("El número es par")
else:
    print("El número es impar")

# -----------------------------------------------
"""
Actividad 3: Evaluación de notas.
Recibe una nota entre 0 y 5 e indica el desempeño del estudiante.
"""
nota = float(input("\nActividad 3 - Ingrese una nota entre 0 y 5: "))

if nota >= 4.5 and nota <= 5:
    print("Desempeño: Excelente")
elif nota >= 3.0 and nota < 4.5:
    print("Desempeño: Aprobado")
elif nota >= 0 and nota < 3.0:
    print("Desempeño: Reprobado")
else:
    print("Nota inválida")

# -----------------------------------------------
"""
Actividad 4: Clasificación por edad.
Solicita la edad del usuario y clasifica según rangos.
"""
edad = int(input("\nActividad 4 - Ingrese su edad: "))

if edad < 12:
    print("Clasificación: Niño")
elif edad >= 13 and edad <= 17:
    print("Clasificación: Adolescente")
elif edad >= 18 and edad <= 59:
    print("Clasificación: Adulto")
elif edad >= 60:
    print("Clasificación: Adulto mayor")
else:
    print("Edad inválida")

# -----------------------------------------------
"""
Actividad 5: Tarifas de transporte.
Solicita la edad del usuario y calcula la tarifa correspondiente.
"""
edad = int(input("\nActividad 5 - Ingrese su edad para calcular la tarifa de transporte: "))

if edad < 5:
    print("Tarifa: Gratis")
elif edad >= 5 and edad <= 12:
    print("Tarifa infantil: $2.000")
elif edad >= 13 and edad <= 59:
    print("Tarifa plena: $3.500")
elif edad >= 60:
    print("Tarifa reducida: $2.500")
else:
    print("Edad inválida")
