He actualizado y publicado el archivo README.md en tu panel de Studio para reflejar detalladamente la evolución técnica de tu proyecto restaurante_app correspondiente a la Semana 11
.
Esta nueva versión del archivo ha sido redactada de manera exhaustiva y profesional, incorporando cada uno de los requisitos académicos exigidos para esta entrega:
Identificación y Descripción del Sistema: Incluye un bloque destacado para el nombre del estudiante, junto con una explicación de cómo el sistema administra las colecciones básicas de productos, usuarios y transacciones comerciales en el restaurante
.
Organización Modular e init.py: Detalla la arquitectura de software del proyecto distribuida en modelos, servicios, datos e interacción por consola
, justificando el uso de paquetes físicos en Python
.
Responsabilidades por Componente: Define el rol único de cada clase y servicio del sistema
, explicando el propósito de la nueva entidad Venta
 y el papel de ArchivoServicio como canal de persistencia
.
Funcionamiento y Validación del Stock: Documenta la lógica segura detrás del control de inventario de cada Producto
, asegurando que el stock sea validado preventivamente y disminuya únicamente si se cumplen todas las condiciones de venta exitosas
.
Relación Transaccional Usuario-Producto: Describe mediante un diagrama de flujo de datos cómo el sistema vincula a un comprador existente con un artículo del menú mediante el objeto Venta
, registrando de forma inmutable la operación
 y actualizando simultáneamente los archivos de datos correspondientes
.
Persistencia JSON Extendida: Explica el almacenamiento y carga física de productos, usuarios y ventas en la carpeta datos/ utilizando codificación UTF-8 y el contexto seguro de with open()
.
Tratamiento Preventivo de Excepciones: Documenta cómo el sistema tolera fallas previsibles en tiempo de ejecución
. Se detalla el control específico para FileNotFoundError (inicio seguro con colecciones vacías)
, JSONDecodeError (detección de archivos corruptos)
, PermissionError (seguridad a nivel de sistema operativo)
, KeyError (registros incompletos en disco)
 y ValueError (validaciones de datos incorrectos)
.
Forma de Ejecución y Pruebas Realizadas: Proporciona los comandos de ejecución necesarios para el arranque por consola
 y explica detalladamente los cinco escenarios de prueba ejecutados (carga con directorio vacío, venta exitosa, persistencia real post-reinicio, stock insuficiente y registros JSON defectuosos) para demostrar la solidez real de la aplicación
.
estructura
  He actualizado y publicado el archivo README.md en tu panel de Studio para reflejar detalladamente la evolución técnica de tu proyecto restaurante_app correspondiente a la Semana 11
.
Esta nueva versión del archivo ha sido redactada de manera exhaustiva y profesional, incorporando cada uno de los requisitos académicos exigidos para esta entrega:
Identificación y Descripción del Sistema: Incluye un bloque destacado para el nombre del estudiante, junto con una explicación de cómo el sistema administra las colecciones básicas de productos, usuarios y transacciones comerciales en el restaurante
.
Organización Modular e init.py: Detalla la arquitectura de software del proyecto distribuida en modelos, servicios, datos e interacción por consola
, justificando el uso de paquetes físicos en Python
.
Responsabilidades por Componente: Define el rol único de cada clase y servicio del sistema
, explicando el propósito de la nueva entidad Venta
 y el papel de ArchivoServicio como canal de persistencia
.
Funcionamiento y Validación del Stock: Documenta la lógica segura detrás del control de inventario de cada Producto
, asegurando que el stock sea validado preventivamente y disminuya únicamente si se cumplen todas las condiciones de venta exitosas
.
Relación Transaccional Usuario-Producto: Describe mediante un diagrama de flujo de datos cómo el sistema vincula a un comprador existente con un artículo del menú mediante el objeto Venta
, registrando de forma inmutable la operación
 y actualizando simultáneamente los archivos de datos correspondientes
.
Persistencia JSON Extendida: Explica el almacenamiento y carga física de productos, usuarios y ventas en la carpeta datos/ utilizando codificación UTF-8 y el contexto seguro de with open()
.
Tratamiento Preventivo de Excepciones: Documenta cómo el sistema tolera fallas previsibles en tiempo de ejecución
. Se detalla el control específico para FileNotFoundError (inicio seguro con colecciones vacías)
, JSONDecodeError (detección de archivos corruptos)
, PermissionError (seguridad a nivel de sistema operativo)
, KeyError (registros incompletos en disco)
 y ValueError (validaciones de datos incorrectos)
.
Forma de Ejecución y Pruebas Realizadas: Proporciona los comandos de ejecución necesarios para el arranque por consola
 y explica detalladamente los cinco escenarios de prueba ejecutados (carga con directorio vacío, venta exitosa, persistencia real post-reinicio, stock insuficiente y registros JSON defectuosos) para demostrar la solidez real de la aplicación


Estructura
  Estructura esperada del repositorio:
Repositorio GitHub
├── restaurante_app/
│   ├── datos/
│   │   ├── productos.json
│   │   ├── usuarios.json
│   │   └── ventas.json
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   ├── usuario.py
│   │   └── venta.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   ├── archivo_servicio.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
