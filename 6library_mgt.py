class book:
    def __init__(self,title,author,available=True):
        self.title = title
        self.author = author
        self.available = available
class library:
    def __init__(self):
        self.books = [] 
    def add_book(self,book):
        self.books.append(book)
    def borrow_book(self,title):
        for i in self.books:
            if i.title == title:
                if i.available:
                    i.available = False

                    print("the book is Borrowed successfully!")
                else:
                    print("The book is already Borrowed!")
                break
        else:
            print("Not found!")
    def return_book(self,title):
        for i in self.books:
            if i.title == title:
                self.available = True  
                print(f"The book {title} is returned Thank You!")      
book1 = book("Fiker Eske Mekaber","Hadis alemayew", True)      

my_library = library()
my_library.add_book(book1)             
        
my_library.borrow_book("Fiker Eske Mekaber")
my_library.borrow_book("Fiker Eske Mekaber")
my_library.return_book("Fiker Eske Mekaber")
print(type(my_library.books[0]))
