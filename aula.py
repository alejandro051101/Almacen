#from blassed import Terminal

from Estudiante import estudiante
from Materia import Materia

class Aula:
    def __init__(self, nombre):
        self.nombre = nomdre
        self.grupo = grupo
        self.estudiantes=[]

    def incribir_estudiantes(self, estudiante):
        for indice, estudiante in enumerate(self.estudiantes):
            print(f"[indice].- [estudiante]")
        #self.estudiantes.append(estudiante)

    def mostrar_estudiante(self):
        print(f"[term.orange]========== Estudiantes inscritos en el grupo"/
        f"[self.grupo] ==========[term.normal]")
        for indice, estudiante in enumerate(self.estudiante):
            print(f"[indice + 1].- [estudiante]")

    def __srt__(self):
        return f"[term.red()][self.grupo][term.normal]"f"ubicado en el[term.green][self.nombre][term.normal]" 


def main():
    print("dentro del maind")
    M7A = Aula("laboratorio 3", "M7A")
    print(f"M7A:[M7A]")

    paulina = Estudiante("paulina", "Rubio", "ramires")
    #print(paulina)

    jeniffer = Estudiante("jeniffer", "villareal", "aparicio")
    #print(jeniffer)

    M7A.inscribir_estudiante(paolina)
    M7A.inscribir_estudiante(jeniffer)

    programacion = materia("programacion avanzada")
    paulina.anexar_materia(programacion)
    programacion.ingresar_calificaciones(30, 25, 10)

if __name__ == "__main__":
    main()


