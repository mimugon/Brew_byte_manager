class Insumo:
    def __init__(self, id, nombre, stock, proveedor):
        self.id = id
        self.nombre = nombre
        self.stock = stock
        self.proveedor = proveedor

    def necesita_reposicion(self):
        return self.stock < 10

    def descripcion(self):
        estado = "URGENTE" if self.necesita_reposicion() else "OK"
        return f"{self.nombre} | Stock: {self.stock} | Proveedor: {self.proveedor} | Estado: {estado}"


class Producto:
    def __init__(self, id, nombre_plato, categoria, precio, id_insumo_principal):
        self.id = id
        self.nombre_plato = nombre_plato
        self.categoria = categoria
        self.precio = precio
        self.id_insumo_principal = id_insumo_principal

    def precio_con_iva(self):
        return round(self.precio * 1.21, 2)

    def descripcion(self):
        return f"{self.nombre_plato} ({self.categoria}) - ${self.precio} | Con IVA: ${self.precio_con_iva()}"


class Barista:
    def __init__(self, id, nombre, apellido, especialidad, turno):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.especialidad = especialidad
        self.turno = turno

    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    def descripcion(self):
        return f"{self.nombre_completo()} | Especialidad: {self.especialidad} | Turno: {self.turno}"
