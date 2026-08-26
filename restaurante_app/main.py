from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante
from servicios.archivo_servicio import ArchivoServicio

# TUPLA: Estructura fija e inmutable para las opciones del menú
OPCIONES_MENU = (
    ("1", "Registrar producto"),
    ("2", "Listar productos"),
    ("3", "Buscar producto"),
    ("4", "Actualizar producto"),
    ("5", "Eliminar producto"),
    ("6", "Registrar usuario"),
    ("7", "Listar usuarios"),
    ("8", "Realizar venta"),
    ("9", "Consultar ventas de un usuario"),
    ("10", "Mostrar categorías únicas"),
    ("0", "Salir")
)

def mostrar_menu() -> None:
    print("\n" + "=" * 45)
    print("        RESTAURANTE APP - SEMANA 11")
    print("=" * 45)
    for num, desc in OPCIONES_MENU:
        if num in ("6", "8", "10"):
            print("-" * 45)
        print(f"{num}. {desc}")
    print("=" * 45)

def registrar_producto_consola(servicio: Restaurante, archivo_srv: ArchivoServicio) -> None:
    print("\n--- REGISTRAR PRODUCTO ---")
    codigo = input("Código del producto: ").strip()
    nombre = input("Nombre del producto: ").strip()
    categoria = input("Categoría del producto: ").strip()
    
    try:
        precio = float(input("Precio del producto ($): "))
        stock = int(input("Stock inicial disponible (unidades): "))
    except ValueError:
        raise ValueError("El precio debe ser un número decimal y el stock un número entero válido.")

    nuevo_producto = Producto(codigo, nombre, categoria, precio, stock)
    
    if servicio.registrar_producto(nuevo_producto):
        archivo_srv.guardar_productos(servicio.listar_productos())
        print("\n✓ ¡Éxito! Producto registrado y guardado de manera persistente en productos.json.")
    else:
        print("\n⚠ Error: Ya existe un producto registrado con ese código.")

def listar_productos_consola(servicio: Restaurante) -> None:
    print("\n--- LISTADO DE PRODUCTOS ---")
    productos = servicio.listar_productos()
    if not productos:
        print("No hay productos registrados en el sistema.")
    else:
        for p in productos:
            print(f"- {p.mostrar_informacion()}")

def buscar_producto_consola(servicio: Restaurante) -> None:
    print("\n--- BUSCAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a buscar: ").strip()
    p = servicio.buscar_producto(codigo)
    if p:
        print(f"\nResultado de la búsqueda:\n  {p.mostrar_informacion()}")
    else:
        print("\n⚠ Producto no encontrado.")

def actualizar_producto_consola(servicio: Restaurante, archivo_srv: ArchivoServicio) -> None:
    print("\n--- ACTUALIZAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto que desea actualizar: ").strip()
    producto_existente = servicio.buscar_producto(codigo)
    
    if not producto_existente:
        print("\n⚠ No se encontró ningún producto con el código proporcionado.")
        return

    print(f"Producto actual: {producto_existente.mostrar_informacion()}")
    nuevo_nombre = input("Ingrese el nuevo nombre: ").strip()
    nueva_categoria = input("Ingrese la nueva categoría: ").strip()
    
    try:
        nuevo_precio = float(input("Ingrese el nuevo precio ($): "))
        nuevo_stock = int(input("Ingrese el nuevo stock disponible: "))
    except ValueError:
        raise ValueError("El precio debe ser un número decimal y el stock un número entero válido.")

    if servicio.actualizar_producto(codigo, nuevo_nombre, nueva_categoria, nuevo_precio, nuevo_stock):
        archivo_srv.guardar_productos(servicio.listar_productos())
        print("\n✓ ¡Éxito! Producto actualizado y sincronizado en productos.json.")
    else:
        print("\n⚠ No se pudo actualizar el producto.")

def eliminar_producto_consola(servicio: Restaurante, archivo_srv: ArchivoServicio) -> None:
    print("\n--- ELIMINAR PRODUCTO ---")
    codigo = input("Ingrese el código del producto a eliminar: ").strip()
    if servicio.eliminar_producto(codigo):
        archivo_srv.guardar_productos(servicio.listar_productos())
        print("\n✓ ¡Éxito! Producto eliminado físicamente del archivo.")
    else:
        print("\n⚠ No se encontró ningún producto con el código proporcionado.")

def registrar_usuario_consola(servicio: Restaurante, archivo_srv: ArchivoServicio) -> None:
    print("\n--- REGISTRAR USUARIO ---")
    identificacion = input("Identificación única del usuario: ").strip()
    nombre = input("Nombre completo del usuario: ").strip()
    correo = input("Correo electrónico de contacto: ").strip()

    nuevo_usuario = Usuario(identificacion, nombre, correo)
    if servicio.registrar_usuario(nuevo_usuario):
        archivo_srv.guardar_usuarios(servicio.listar_usuarios())
        print("\n✓ ¡Éxito! Usuario registrado y persistido en usuarios.json.")
    else:
        print("\n⚠ Error: Ya existe un usuario registrado con esa identificación.")

def listar_usuarios_consola(servicio: Restaurante) -> None:
    print("\n--- LISTADO DE USUARIOS ---")
    usuarios = servicio.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados en el sistema.")
    else:
        for u in usuarios:
            print(f"- {u.mostrar_informacion()}")

def realizar_venta_consola(servicio: Restaurante, archivo_srv: ArchivoServicio) -> None:
    print("\n--- REALIZAR VENTA ---")
    identificacion = input("Identificación única del usuario comprador: ").strip()
    codigo_producto = input("Código del producto a vender: ").strip()
    
    try:
        cantidad = int(input("Cantidad de unidades a adquirir: "))
    except ValueError:
        raise ValueError("La cantidad de venta debe ser un número entero válido.")

    if servicio.vender_producto(codigo_producto, identificacion, cantidad):
        # Actualización simultánea tras una venta válida
        archivo_srv.guardar_ventas(servicio.listar_ventas())
        archivo_srv.guardar_productos(servicio.listar_productos())
        print("\n✓ ¡Éxito! Venta registrada correctamente. Los inventarios fueron actualizados.")
    else:
        print("\n⚠ Operación rechazada. Causas probables:")
        print("  - El usuario o producto ingresado no existe en el sistema.")
        print("  - La cantidad ingresada es menor o igual a cero.")
        print("  - No hay suficiente stock físico disponible para realizar la venta.")

def consultar_ventas_usuario_consola(servicio: Restaurante) -> None:
    print("\n--- CONSULTAR VENTAS POR USUARIO ---")
    identificacion = input("Ingrese la identificación del usuario comprador: ").strip()
    usuario = servicio.buscar_usuario(identificacion)
    
    if not usuario:
        print("\n⚠ Error: El usuario no está registrado en el restaurante.")
        return

    ventas_usuario = servicio.consultar_ventas_usuario(identificacion)
    
    print(f"\nHistorial de Compras: {usuario.nombre} (ID: {usuario.identificacion})")
    print("-" * 55)
    if not ventas_usuario:
        print("Este usuario no registra compras o consumos en el sistema.")
    else:
        for v in ventas_usuario:
            p = servicio.buscar_producto(v.producto_codigo)
            nombre_prod = p.nombre if p else "Producto Eliminado"
            print(f"  * Código: {v.producto_codigo:<8} | Nombre: {nombre_prod:<15} | Cantidad: {v.cantidad}")
    print("-" * 55)

def mostrar_categorias_consola(servicio: Restaurante) -> None:
    print("\n--- CATEGORÍAS REGISTRADAS (CONJUNTO ÚNICO) ---")
    categorias = servicio.obtener_categorias_unicas()
    if not categorias:
        print("No hay categorías de productos en el sistema actualmente.")
    else:
        print("Categorías disponibles (sin repetir):")
        for cat in sorted(categorias):
            print(f"  * {cat}")

def main() -> None:
    archivo_srv = ArchivoServicio(
        ruta_productos="datos/productos.json",
        ruta_usuarios="datos/usuarios.json",
        ruta_ventas="datos/ventas.json"
    )

    # Reconstrucción de objetos válidos al iniciar el programa
    productos_persistidos = archivo_srv.cargar_productos()
    usuarios_persistidos = archivo_srv.cargar_usuarios()
    ventas_persistidas = archivo_srv.cargar_ventas()

    servicio = Restaurante(productos_persistidos, usuarios_persistidos, ventas_persistidas)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (0-10): ").strip()

        if opcion == "0":
            print("\nGuardando sesiones y cerrando de forma segura... ¡Hasta pronto!")
            break

        try:
            if opcion == "1":
                registrar_producto_consola(servicio, archivo_srv)
            elif opcion == "2":
                listar_productos_consola(servicio)
            elif opcion == "3":
                buscar_producto_consola(servicio)
            elif opcion == "4":
                actualizar_producto_consola(servicio, archivo_srv)
            elif opcion == "5":
                eliminar_producto_consola(servicio, archivo_srv)
            elif opcion == "6":
                registrar_usuario_consola(servicio, archivo_srv)
            elif opcion == "7":
                listar_usuarios_consola(servicio)
            elif opcion == "8":
                realizar_venta_consola(servicio, archivo_srv)
            elif opcion == "9":
                consultar_ventas_usuario_consola(servicio)
            elif opcion == "10":
                mostrar_categorias_consola(servicio)
            else:
                print("\n⚠ Opción no válida. Por favor, seleccione un número entre 0 y 10.")
        
        except ValueError as ve:
            print(f"\n⚠ Error de Validación: {ve}")
        except Exception as e:
            print(f"\n⚠ Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    main()