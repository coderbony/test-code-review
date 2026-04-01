import os
password = "admin123"
def login(user):
    query = "SELECT * FROM users WHERE name = " + user
    return query
    print("hello")
