\# A01363436\_A5.2



\## Actividad 5.2 – Ejercicio de programación 2 y análisis estático



\### Descripción del Programa



El programa computeSales.py calcula el total de ventas de una empresa utilizando dos archivos en formato JSON:



1\. Un archivo con el catálogo de precios de los productos, que en este caso son frutas.

2\. Un archivo con el registro de ventas realizadas por producto.



El sistema realiza las siguientes acciones:



\- Lee ambos archivos JSON.

\- Verifica que el formato sea correcto.

\- Calcula el total multiplicando precio por cantidad.

\- Muestra el resultado en pantalla.

\- Genera un archivo llamado SalesResults.txt.

\- Mide el tiempo de ejecución del programa.

\- Cumple con el estándar de codificación PEP8.



---



\## Requisitos



\- Python 3

\- flake8

\- pylint



Instalación de herramientas:



pip install flake8

pip install pylint



---



\## Forma de Ejecución



Desde la terminal (Anaconda Prompt), ubicándose en la carpeta del proyecto (C:\\Users\\blanc\\OneDrive\\Documents\\A01363436\_A5.2):



python computeSales.py priceCatalogue.json salesRecord.json



---



\## Ejemplo de Salida



RESULTADOS DE VENTAS

-------------------------

Total de ventas: $1323.00

Tiempo de ejecución: 0.0000 segundos



---



\## Archivo Generado



El programa genera automáticamente un archivo:



SalesResults.txt



Este archivo contiene el total calculado y el tiempo de ejecución.



---



\## Pruebas Realizadas



\### Pruebas Dinámicas



Se ejecutó el programa con distintos archivos JSON verificando:



\- Cálculo correcto del total.

\- Manejo de productos inexistentes.

\- Generación correcta del archivo de resultados.

\- Medición del tiempo de ejecución.



\### Pruebas Estáticas



Se utilizaron herramientas de análisis estático para validar la calidad del código:



flake8 computeSales.py

pylint computeSales.py



Resultados obtenidos:

\- Sin errores de estilo ni sintaxis en flake8.

\- computeSales.py:1:0: C0103: Module name "computeSales" doesn't conform to snake\_case naming style (invalid-name)

\- Calificación de 9.80/10 en pylint.



---



\## Conceptos Aplicados



\- Uso de herramientas de análisis estático (flake8 y pylint).

\- Manejo de archivos JSON.

\- Manejo de errores.

\- Medición de tiempo de ejecución.

\- Cumplimiento del estándar PEP8.



---



\## Conclusión



El programa cumple con todos los requerimientos establecidos en la actividad:



\- Procesa archivos con múltiples registros.

\- Maneja errores sin detener la ejecución.

\- Genera resultados claros y legibles.

\- Cumple con buenas prácticas de codificación.

\- Integra herramientas de validación estática.



Repositorio desarrollado para la Actividad 5.2.



