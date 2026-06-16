class Usuario:

    #Constructor
    def __init__(self, id, nombre, matricula, carrera, activo):
        self.id = id
        self.nombre = nombre
        self.matricula = matricula
        self.carrera = carrera
        self.activo = activo

    def mostrar_info(self):
        self.activo = True

    def desactivar(self):
        self.activo = False
    
    def mostrar_info(self):
        return f"ID: {self.id}, Nombre: {self.nombre}, Matrícula: {self.matricula}, Carrera: {self.carrera.nombre_carrera}, Correo: {self.correo}, Activo: {self.activo}"