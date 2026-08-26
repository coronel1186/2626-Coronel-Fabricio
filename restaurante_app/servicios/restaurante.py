from typing import List, Optional, Set
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta

class Restaurante:
    def __init__(self, productos: List[Producto], usuarios: List[Usuario], ventas: List[Venta]) -> None:
        self._productos: List[Producto] = productos
        self._usuarios: List[Usuario] = usuarios
        self._ventas: List[Venta] = ventas

    # --- CRUD de Productos ---
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False
        self._productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        codigo_limpio = codigo.strip()
        for p in self._productos:
            if p.codigo == codigo_limpio:
                return p
        return None

    def actualizar_producto(self, codigo: str, nuevo_nombre: str, nueva_categoria: str, nuevo_precio: float, nuevo_stock: int) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        validador = Producto(codigo, nuevo_nombre, nueva_categoria, nuevo_precio, nuevo_stock)
        producto.nombre = validador.nombre
        producto.categoria = validador.categoria
        producto.precio = validador.precio
        producto.stock = validador.stock
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        self._productos.remove(producto)
        return True

    def listar_productos(self) -> List[Producto]:
        return self._productos.copy()

    # --- CRUD de Usuarios ---
    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False
        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Optional[Usuario]:
        id_limpia = identificacion.strip()
        for u in self._usuarios:
            if u.identificacion == id_limpia:
                return u
        return None

    def actualizar_usuario(self, identificacion: str, nuevo_nombre: str, nuevo_correo: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        validador = Usuario(identificacion, nuevo_nombre, nuevo_correo)
        usuario.nombre = validador.nombre
        usuario.correo = validador.correo
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> List[Usuario]:
        return self._usuarios.copy()

    # --- Operación Principal: vender_producto ---
    def vender_producto(self, codigo_producto: str, identificacion_usuario: str, cantidad: int) -> bool:
        """
        Relaciona un usuario con un producto vendido y disminuye el stock disponible.
        """
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        # Validaciones de pre-condición
        if usuario is None or producto is None:
            return False
        if cantidad <= 0 or producto.stock < cantidad:
            return False

        # Operación sobre el stock
        producto.disminuir_stock(cantidad)

        # Registro de la relación en la colección de ventas
        venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self._ventas.append(venta)
        return True

    # --- Consulta de Ventas de un Usuario (Recorrido y Filtrado) ---
    def consultar_ventas_usuario(self, identificacion_usuario: str) -> List[Venta]:
        id_limpia = identificacion_usuario.strip()
        ventas_usuario: List[Venta] = []
        for venta in self._ventas:
            if venta.usuario_id == id_limpia:
                ventas_usuario.append(venta)
        return ventas_usuario

    def listar_ventas(self) -> List[Venta]:
        return self._ventas.copy()

    def obtener_categorias_unicas(self) -> Set[str]:
        return {p.categoria for p in self._productos}