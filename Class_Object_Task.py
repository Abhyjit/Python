class Laptop:
    def __init__(self,brand,processor,ram,storage):
        self.Brand = brand
        self.Processor = processor
        self.Ram = ram
        self.Storage = storage
    def Display(self):
        print("Laptop configurations are - ", )
        print("Brand ",self.Brand)
        print("Processor ", self.Processor)
        print("Ram ",self.Ram)
        print("Storage ", self.Storage)

Laptop_1 = Laptop("HP","Intel","32GB","64GB")
Laptop_1.Display()

class Product:
    def __init__(self,id,name,quantity,price):
        self.Id = id 
        self.Name = name
        self.Quantity = quantity
        self.Price = price
    def Display(self):
        print(" ")
        print("Product details are - ", )
        print("Product ID",self.Id)
        print("Product Name ", self.Name)
        print("Product quantity ",self.Quantity)
        print("Product Price ", self.Price)

Product_1 = Product(101,"Intel",2,120000)
Product_1.Display()

class Movie:
    def __init__(self,name,director,language,year):
         
        self.Name = name
        self.Director = director
        self.Language = language
        self.Year = year
    def Display(self):
        print(" ")
        print("Movie details are - ",)
        print("Movie Name ", self.Name)
        print("Movie's director name ",self.Director)
        print("Language ", self.Language)
        print("Release year ",self.Year)

Movie_1 = Movie("Bahubali","rajamoouli","telugu","2015")
Movie_1.Display()

class rectangle:
    def __init__(self,length,breadth):
        self.Length = length
        self.Breadth = breadth
    def Display(self):
        print(" ")
        print("The length of the rectangle is ",self.Length)
        print("The breadth of the rectangle is ",self.Breadth)
        print("The area of the rectangle is ", self.Length * self.Breadth)

rectangle1= rectangle(5,10)
rectangle1.Display()