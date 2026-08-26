import json
import os
from typing import List
from modelos.producto import Producto
from modelos.usuario import Usuario
from modelos.venta import Venta

class ArchivoServicio:
    def __init__(
        self, 
        ruta_productos: str = "datos/productos.json", 
        ruta_usuarios: str = "datos/usuarios.json", 
        ruta_ventas: str = "datos/ventas.json"
    ) -> None:
        self._ruta_productos: str = ruta_productos
        self._ruta_usuarios: str = ruta_usuarios
        self._ruta_ventas: str = ruta_ventas

    def _guardar(self, ruta: str, datos_serializados: list) -> None:
        try:
            directorio = os.path.dirname(ruta)
            if directorio and not os.path.exists(directorio):
                os.makedirs(directorio, exist_ok=True)
            with open(ruta, "w", encoding="utf-8") as f:
                json.dump(datos_serializados, f, indent=4, ensure_ascii=False)
        except PermissionError:
            print(f"\n[Error de Permisos] No se poseen los permisos de escritura para: {ruta}")
        except Exception as e:
            print(f"\n[Error Inesperado] No se pudo guardar la colección en '{ruta}': {e}")

    def _cargar(self, ruta: str) -> list:
        if not os.path.exists(ruta):
            # FileNotFoundError controlado preventivamente: inicia normal con lista vacía
            return []
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                datos = json.load(f)
                if isinstance(datos, list):
                    return datos
                return []
        except json.JSONDecodeError:
            print(f"\n[Error Crítico] El archivo '{ruta}' no posee un formato JSON válido.")
            print("El sistema iniciará con una colección vacía para proteger la ejecución.")
            return []
        except PermissionError:
            print(f"\n[Error de Permisos] No se poseen permisos de lectura para el archivo: {ruta}")
            return []
        except Exception as e:
            print(f"\n[Error Inesperado] No se pudo cargar el archivo '{ruta}': {e}")
            return []

    # --- Métodos de guardado ---
    def guardar_productos(self, productos: List[Producto]) -> None:
        self._guardar(self._ruta_productos, [p.to_dict() for p in productos])

    def guardar_usuarios(self, usuarios: List[Usuario]) -> None:
        self._guardar(self._ruta_usuarios, [u.to_dict() for u in usuarios])

    def guardar_ventas(self, ventas: List[Venta]) -> None:
        self._guardar(self._ruta_ventas, [v.to_dict() for v in ventas])

    # --- Métodos de carga con control de inconsistencias (KeyError/ValueError) ---
    def cargar_productos(self) -> List[Producto]:
        datos = self._cargar(self._ruta_productos)
        productos: List[Producto] = []
        for indice, item in enumerate(datos):
            try:
                productos.append(Producto.from_dict(item))
            except KeyError as ke:
                print(f"\n[Inconsistencia] Registro de producto #{indice+1} omitido: {ke}")
            except ValueError as ve:
                print(f"\n[Inconsistencia] Registro de producto #{indice+1} contiene datos inválidos: {ve}")
        return productos

    def cargar_usuarios(self) -> List[Usuario]:
        datos = self._cargar(self._ruta_usuarios)
        usuarios: List[Usuario] = []
        for indice, item in enumerate(datos):
            try:
                usuarios.append(Usuario.from_dict(item))
            except KeyError as ke:
                print(f"\n[Inconsistencia] Registro de usuario #{indice+1} omitido: {ke}")
            except ValueError as ve:
                print(f"\n[Inconsistencia] Registro de usuario #{indice+1} contiene datos inválidos: {ve}")
        return usuarios

    def cargar_ventas(self) -> List[Venta]:
        datos = self._cargar(self._ruta_ventas)
        ventas: List[Venta] = []
        for indice, item in enumerate(datos):
            try:
                ventas.append(Venta.from_dict(item))
            except KeyError as ke:
                print(f"\n[Inconsistencia] Registro de venta #{indice+1} omitido: {ke}")
            except ValueError as ve:
                print(f"\n[Inconsistencia] Registro de venta #{indice+1} contiene datos inválidos: {ve}")