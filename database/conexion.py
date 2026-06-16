import psycopg2
class Conexion:

    @staticmethod
    def obtener_conexion():
        return psycopg2.connect(
            host = "localhost",
            database = "Biblioteca_3b26",
            user = "postgres",
            password = "Covetingfuture16",
            port = 5432
        )
