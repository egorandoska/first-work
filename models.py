class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

class App:
    def __init__(self, name, description, user):
        self.name = name
        self.description = description
        self.user = user
