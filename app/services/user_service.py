from app.database.mongodb import users_collection

def get_user_by_email(email):
    return users_collection.find_one({"email": email})

def create_user(email, password):
    users_collection.insert_one({
        "email": email,
        "password": password
    })
