class client:
    def __init__(self,name,age,amount):
        self.name = name
        self.age = age
        self.amount = amount


class bank:
    def __init__(self):
        self.clients = []
    def add_client(self,client):
        self.clients.append(client)
    def add_money(self,name,amount):
        for i in self.clients:
            if i.name == name:
                i.amount += amount
            else:
                print("person is not found") 
            break    
        else:
            print("please register as client first!") 
    def withdraw_money(self,name,amount):
        for i in self.clients:
            if i.name == name:
                if i.amount >= amount:
                    i.amount -= amount
        print(f"Thank You for using Our Bank Your money is {i.amount}")         



client1 =client("kirubel Endalew",25,10000)  

my_bank = bank()
my_bank.add_client(client1)
my_bank.withdraw_money("kirubel Endalew",50)
    