# Flask + MongoDB (MVC) - Requisitos
Este proyecto implementa un **CRUD básico** con **Flask** y **MongoDB** siguiendo el patrón **MVC**.  
Está diseñado para aceptar solicitudes HTTP (REST API), que se pueden probar fácilmente con **Postman**.

# Crear un entorno virtual
python -m venv env

# Activar el entorno virtual
# En Windows (PowerShell)
venv\Scripts\activate

# En Linux/Mac
source venv/bin/activate

# Instalar flask y dependencias para mongo dentro del entorno virtual
pip install flask flask-pymongo

## Ejecuta la aplicación con:
python app.py


## Exportar dependencias (OPCIONAL)
pip freeze > requirements.txt

## si otra persona requiere las dependencias al usar el proyecto en otro equipo
pip install -r requirements.txt

## La api estará lista en:
http://localhost:5000
POST → http://localhost:5000/users
GET  → http://localhost:5000/users 
GET  → http://localhost:5000/users/<id>
PUT  → http://localhost:5000/users/<id>





