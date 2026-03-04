class Persona(object):
    def __init__(self):
        self.nombre = ""
        self.apelldios = ""
        
    def leerDatosPersona(self):
        self.nombre = input("Nombre:")
        self.apelldios = input("Apellidos: ")
        
    def mostrarDatosPersona(self):
        print(self.nombre,self.apelldios)         