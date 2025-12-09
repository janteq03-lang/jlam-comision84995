# class Auto:
#     def __init__(self, color, modelo, marca):
#         if color == "blanco":
#             raise ValueError ("No se permite color blanco")
#         self.color = color
#         self.modelo = modelo
#         self.marca = marca

"""
Actividad: Implementación en Python
Implementar la Clase de Alumno, directamente en Python.
Aclaraciones Generales:
- El método imprimir, deberá mostrar por pantalla el nombre y la nota del estudiante.
- El método resultado, evalúa la nota correspondiente del estudiante. Si el estudiante saca menos de 5 puntos desaprueba la materia, más de 5 puntos aprueba.
    Tip: Para la realización de este apartado, es necesario trabajar con estructuras condicionales.
- Se deberá instanciar, al menos, dos objetos pertenecientes a la clase Alumno.
"""

class Alumno:
    def __init__ (self, nombre, nota):
        self.nombre = nombre
        self.nota = nota
        
    def imprimir(self):
        print(f"Alumno: {self.nombre} y la Nota: {self.nota}")
        
    
    def resultado (self):
        if self.nota < 5:
            return f"{self.nombre} desaprobo la materia"
        return f"{self.nombre} ALUMNO APROBADO"
        
        
alumno_1 = Alumno ("Jose", 4)
alumno_2 = Alumno ("Luis", 6)

print (alumno_1.imprimir())
print (alumno_1.resultado())
print (alumno_2.imprimir())
print (alumno_2.resultado())