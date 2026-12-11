Sistema Caffenio

Un sistema diseñado para tanto los clientes, trabajadores y directores de la empresa Caffenio

Este sistema esta construido en varios módulos construidos en el lenguaje de programación Python, siendo el archivo principal (main):
sistemacaffenio.py 

Para la interfaz usamos la librería Tkinter, aunque tambien lo complementamos con otros librerias como Matplotlib (para las gráficas de barra y pastel), Statistics (para el calculos estadisticos como el promedio o la moda), Os (para que encuentre y guarde correctamente los datos en los archivos json), Json (para crear y almacenar datos en archivos formato json, esto con el fin de que al cerrar el programa, los cambios queden guardados), y Datetime (para registrar fecha y hora de, por ejemplo, los pedidos del cliente)

El cliente prodrá ver el menú, asi como saber si hay existencias o no de algún productos en particular. De ahi procede a ordenar el productos (si es un café, tenemos 3 tamaños; chico, mediano o grande), una vez hecho la orden, puede pagarlo de una vez, o agregarlo al carrito, una vez que el cliente ya termine de ordenar, procede a pagar ingresando su nombre, el dinero a depositar, además de opcionalmente ingresar con cupón de descuento, calificar su experiencia con estellas (del rango de 1 a 5), y escribir un comentario sobre su experiencia o mejoras que se le pueden hacer al sistema.

El trabajador podrá modificar las existencias de los productos, añadir productos (ya sea cafe, o algun otro producto), estableciendo también precio (o precios) y existencias iniciales, y eliminar productos.

El director podrá ver las estadisticas de venta (con graficas de barras), ver las calificaciones que los clientes le estan dando al sistema (con una grafica de pastel), asi como ver los comentarios de los clientes, contratar o despedir trabajadores, y agregar o eliminar cupones de descuento.

Cabe mencionar que tanto para los trabajadores como directores, ellos tienen que registrarse con su número clave y contraseña.



