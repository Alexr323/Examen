def evaluar(cal):
    if cal >= 90:
        return "Excelente"
    elif cal >= 80:
        return "Bueno"
    elif cal >= 60:
        return "Aprobado"
    else:
        return "Reprobado"
def pedir_nota(materia):
    nota = float(input(materia + ": "))
    while nota < 0 or nota > 100:
        print("Error: la calificación debe estar entre 0 y 100.")
        nota = float(input(materia + ": "))
    return nota
n = int(input("¿Cuántos estudiantes? "))
for i in range(n):
    print("\nEstudiante", i + 1)
    c1 = pedir_nota("Calificacion en Matematica")
    c2 = pedir_nota("Calificacion en Espanol")
    c3 = pedir_nota("Calificacion en Sociales")
    c4 = pedir_nota("Calificacion en Naturales")
    print("Tu calificacion en Matematica es:", evaluar(c1))
    print("Tu calificacion en Espanol es:", evaluar(c2))
    print("Tu calificacion en Sociales es:", evaluar(c3))
    print("Tu calificacion en Naturales es:", evaluar(c4))
