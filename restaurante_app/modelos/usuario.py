class Usuario:
    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        if not identificacion or not identificacion.strip():
            raise ValueError("La identificación del usuario no puede estar vacía.")
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
        if not correo or not correo.strip():
            raise ValueError("El correo del usuario no puede estar vacío.")

        self._identificacion: str = identificacion.strip()
        self._nombre: str = nombre.strip()
        self._correo: str = correo.strip()

    @property
    def identificacion(self) -> str:
        return self._identificacion

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El nombre no puede modificarse a un valor vacío.")
        self._nombre = valor.strip()

    @property
    def correo(self) -> str:
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El correo no puede modificarse a un valor vacío.")
        self._correo = valor.strip()

    def to_dict(self) -> dict:
        return {
            "identificacion": self._identificacion,
            "nombre": self._nombre,
            "correo": self._correo
        }

    @classmethod
    def from_dict(cls, datos: dict) -> "Usuario":
        try:
            return cls(
                identificacion=datos["identificacion"],
                nombre=datos["nombre"],
                correo=datos["correo"]
            )
        except KeyError as e:
            raise KeyError(f"Falta el campo obligatorio {e} en los datos del usuario.")
        except ValueError as e:
            raise ValueError(f"Formato de datos incorrecto en el diccionario del usuario: {e}")

    def mostrar_informacion(self) -> str:
        return f"ID: {self._identificacion} | Nombre: {self._nombre} | Correo: {self._correo}"