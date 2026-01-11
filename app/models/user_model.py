def user_helper(user):
    return {
        "id": str(user["_id"]),
        "email": user["email"],
        "password": user["password"]
    }
