Ejemplo de colecciones

Colección: categorias
[
  { "_id": ObjectId("64fb0c9b1234abcd5678ef90"), "nombre": "Granos" },
  { "_id": ObjectId("64fb0c9b9876abcd5432ef21"), "nombre": "Enlatados" }
]
Colección: productos
[
  { "producto": "Arroz", "idCategoria": ObjectId("64fb0c9b1234abcd5678ef90") },
  { "producto": "Fríjol", "idCategoria": ObjectId("64fb0c9b1234abcd5678ef90") },
  { "producto": "Salchichas", "idCategoria": ObjectId("64fb0c9b9876abcd5432ef21") }
]
Consulta con $lookup
db.productos.aggregate([
  {
    $lookup: {
      from: "categorias",
      localField: "idCategoria",
      foreignField: "_id",
      as: "categoria"
    }
  }
])


Resultado de $lookup
[
  {
    "producto": "Arroz",
    "idCategoria": ObjectId("64fb0c9b1234abcd5678ef90"),
    "categoria": [ { "_id": ObjectId("64fb0c9b1234abcd5678ef90"), "nombre": "Granos" } ]
  },
  {
    "producto": "Fríjol",
    "idCategoria": ObjectId("64fb0c9b1234abcd5678ef90"),
    "categoria": [ { "_id": ObjectId("64fb0c9b1234abcd5678ef90"), "nombre": "Granos" } ]
  },
  {
    "producto": "Salchichas",
    "idCategoria": ObjectId("64fb0c9b9876abcd5432ef21"),
    "categoria": [ { "_id": ObjectId("64fb0c9b9876abcd5432ef21"), "nombre": "Enlatados" } ]
  }
]
Consulta con $unwind y $project
db.productos.aggregate([
  {
    $lookup: {
      from: "categorias",
      localField: "idCategoria",
      foreignField: "_id",
      as: "categoria"
    }
  },
  { $unwind: "$categoria" },
  {
    $project: {
      _id: 0,
      producto: 1,
      categoria: "$categoria.nombre"
    }
  }
])
Resultado final limpio
[
  { "producto": "Arroz", "categoria": "Granos" },
  { "producto": "Fríjol", "categoria": "Granos" },
  { "producto": "Salchichas", "categoria": "Enlatados" }
]
