class Venta:
    def __init__(self, usuario_id: str, producto_codigo: str, cantidad: int) -> None:
        if not usuario_id or not usuario_id.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        if not producto_codigo or not producto_codigo.strip():
            raise ValueError("El código del producto no puede estar vacío.")
        if cantidad <= 0:
            raise ValueError("La cantidad vendida debe ser mayor que cero.")

        self._usuario_id: str = usuario_id.strip()
        self._producto_codigo: str = producto_codigo.strip()
        self._cantidad: int = cantidad

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @property
    def producto_codigo(self) -> str:
        return self._producto_codigo

    @property
    def cantidad(self) -> int:
        return self._cantidad

    def to_dict(self) -> dict:
        return {
            "usuario_id": self._usuario_id,
            "producto_codigo": self._producto_codigo,
            "cantidad": self._cantidad
        }

    @classmethod
    def from_dict(cls, datos: dict) -> "Venta":
        try:
            return cls(
                usuario_id=datos["usuario_id"],
                producto_codigo=datos["producto_codigo"],
                cantidad=int(datos["cantidad"])
            )
        except KeyError as e:
            raise KeyError(f"Falta el campo obligatorio {e} en los datos de la venta.")
        except ValueError as e:
            raise ValueError(f"Formato de datos incorrecto en el diccionario de la venta: {e}")