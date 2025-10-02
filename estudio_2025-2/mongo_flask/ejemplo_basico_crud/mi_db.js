// Seleccionar la base de datos (si no existe, se crea automáticamente)
use("mi_db");

// Crear colección 'usuarios' e insertar algunos documentos de prueba
db.usuarios.insertMany([
  {
    nombre: "Juan",
    edad: 25,
    ciudad: "Bogotá"
  },
  {
    nombre: "Ana",
    edad: 30,
    ciudad: "Medellín"
  },
  {
    nombre: "Luis",
    edad: 28,
    ciudad: "Cali"
  }
]);

// Verificar los documentos insertados
print("Usuarios insertados:");
printjson(db.usuarios.find().toArray());
