from bson.objectid import ObjectId

class UserModel:
    """
    Modelo de dominio para la colección 'usuarios' en MongoDB.
    Implementa operaciones CRUD usando métodos estáticos.
    """
    collection = None  # atributo de clase que guardará la referencia a la colección

    @staticmethod
    def init(mongo):
        UserModel.collection = mongo.db.usuarios

    @staticmethod
    def create_user(data):
        return UserModel.collection.insert_one(data).inserted_id

    @staticmethod
    def get_all_users():
        return list(UserModel.collection.find())

    @staticmethod
    def get_user(user_id):
        return UserModel.collection.find_one({"_id": ObjectId(user_id)})

    @staticmethod
    def update_user(user_id, data):
        return UserModel.collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": data}
        )

    @staticmethod
    def delete_user(user_id):
        return UserModel.collection.delete_one({"_id": ObjectId(user_id)})
