def find_user(request, database):
    user_id = request.args["id"]
    return database.execute("SELECT * FROM users WHERE id = ?", (user_id,))
