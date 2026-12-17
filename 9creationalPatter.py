### EXAMPLE FOR SINGLTON (CREATIONAL)
# one class created only once keza esun degmo degmo metekem new


class FakeDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def add_user(self,name):
        self.users.append(name)


db1 = FakeDatabase()
db2 = FakeDatabase()

db1.add_user("kirubel")
print(db2.users)
print(db1 is db2)