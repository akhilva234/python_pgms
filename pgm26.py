class Publisher:
    def __init__(self,pub_name):
        self.pub_name=pub_name
    def display_details(self):
        print("Publisher Name:",self.pub_name)

class Book(Publisher):
    def __init__(self, pub_name,book_name,cost,edition):
        super().__init__(pub_name)
        self.book_name = book_name
        self.cost = cost
        self.edition = edition 
    
    def display_details(self):
        print("Book name:",self.book_name," Book Cost:",self.cost," Edition:",self.edition)
        super().display_details()


b1 = Book("DC BOOKS","Aadujeevitham",250,3)
b1.display_details()
         