

class Materia:

    def __init__(self, nombre):
                 self.nombre = nombre
                 self.horario =
                 self.memario =
                 self.calificaciones = []

    def ingresar_calificaciones(self, numero1, numereo2, numero3):
            self.calificaciones.appened(numero1)
            self.calificaciones.appened(numereo2)
            self.calificaciones.appened(numero3)

    def mostrar_resultados(self):
            for calif in self.calificaciones:
                    print(calif, end=" ")
    
    def calcular_promedio(self):
            resultado = 0
            for calif in self.calificaciones:
                    resultado = resultado + calif
                resultado = resultado / len(self.calificaciones)
            return resultado

    def  __str__(self):
            return ""