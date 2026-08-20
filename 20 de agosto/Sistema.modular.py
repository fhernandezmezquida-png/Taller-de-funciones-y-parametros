class Estudiante:
    def __init__(self, nombre, promedio, nota1, nota2, nota3):
        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3
        self.calificaciones = [nota1, nota2, nota3]
        self.promedio = self.calcular_promedio(self.calificaciones)
    
    def estado(self):
        if self.promedio >= 3.0:
            return "Aprobado"
        else:
            return "Reprobado"

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Promedio: {self.promedio:.2f}")
        print(f"Nota 1: {self.nota1}")
        print(f"Nota 2: {self.nota2}")
        print(f"Nota 3: {self.nota3}")
        print(f"Estado: {self.estado()}")

    def calcular_promedio(self, calificaciones):
        if len(calificaciones) == 0 or len(calificaciones) > 100:
            return 0
        return sum(calificaciones) / len(calificaciones)
    
    def agregar_calificacion(self, calificacion):
        if len(self.calificaciones) >= 100:
            raise ValueError("No se pueden agregar más de 100 calificaciones")
        self.calificaciones.append(calificacion)
        self.promedio = self.calcular_promedio(self.calificaciones)
        
    def reporte(self):
        return self.promedio < 3.0


if __name__ == "__main__":
    estudiante = Estudiante("Ana", 0, 4, 3, 5)
    estudiante.mostrar_informacion()
