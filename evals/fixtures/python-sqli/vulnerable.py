def find_user(request, database):
    user_id = request.args["id"]
    query = "SELECT * FROM users WHERE id = " + user_id
    return database.execute(query)
