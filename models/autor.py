class Autor:

    #Constructor 
    def __init___(self,id,nombre):
        self.id = id
        self.nombre = nombre 

    def mostrar_info(self):
        return f"ID: {self.id}, Nombre: {self.nombre}"
    