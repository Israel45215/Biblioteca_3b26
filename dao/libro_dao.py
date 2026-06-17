from database.conexion import Conexion 
from models.libro import Libro

class LibroDAO:

    def onbtener_todo(self): 
        conexion = Conexion.obtener_conexion()
        cursor =conexion.cursor()

        cursor.execute("SELECT * FROM libro")
        registros = cursor.fetchall()

        libros = []
        for registro in registro :
             libro = Libro(
                 id = registro [0],
                 autor = registro [1],
                 isbn = registro [2],
                 disponible = registro [3]
             )