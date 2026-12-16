class FakeDatabase:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.users =  []
        return cls._instance

    def add_user(self,name):
        self.users.append(name)


db1 = FakeDatabase()
db2 = FakeDatabase()

db1.add_user("kirubel")
print(db2.users)
print(db1 is db2)