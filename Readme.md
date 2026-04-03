# Sistema de Inventario de Farmacia

Esta tarea/proyecto consiste en un sistema de inventario de farmacias, en donde se gestiona los medicamentos que se venden en tal farmacia

## Descripcion

Un sistema web de inventario para farmacias hecho con Python, el cual permite la gestion de inventarios de farmacias con operaciones CRUD, incluyendo pruebas automatizadas con Selenium, generacion de reportes y capturas como evidencia

## Herramientas utilizadas

- Python (Flask)
- SQLite
- HTML y CSS
- Selenium
- Pytest

## Funcionalidades principales

- Inicio de sesion de administrador/empleado
- Registro de medicamentos
- Lista de medicamentos disponibles
- Editar y actualizar datos de los medicamentos ya ingresados
- Eliminacion de los medicamentos

## Pruebas automatizadas

Se hicieron pruebas automatizadas utilizando Selenium para validar:

- Inicio de sesion correcto
- Validacion de credenciales
- Manejo de campos vacios
- Operaciones CRUD

## Reportes

Se generan reportes HTML con los resultados de las pruebas, permitiendo verificar si el sistema funciona correctamente o presenta errores

## Evidencias

Se capturan automaticamente imagenes de cada una de las pruebas que se realiza

## Datos para poder ingresar al sistema

- Email: sathadmin@farmacenter.com
- Contraseña: Admin2508*

## Como ejecutar el sistema

1. Entrar a la carpeta del proyecto
2. Ejecutar el app.py
3. Ingresar al enlace "http://127.0.0.1:5000" en el navegador

## Reportes e documentacion

Al ya tener el programa corriendo, se puede usar en la terminal "pytest tests/ -v" para hacer las pruebas, para generar los reportes en html, se usa "pytest tests/ --html=reportes/reporte_general.html --self-contained-html"

