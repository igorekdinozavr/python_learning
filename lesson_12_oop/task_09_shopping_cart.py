class Product:
    def __init__(self, name, price):
        self.name=name
        self.price=price
class ShoppingCart:
    def __init__(self):
        self.products=[]
    def add_product(self,product):
        self.products.append(product)
    def show_products(self):
        for product in self.products:
            print(product.name)
            print(product.price)
    def remove_product(self,name):
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print("Товар удален")
                return
        print('Товар не найден')
    def calculate_total(self):
        total=0
        for product in self.products:
            total=total+product.price
        print(total)
cart=ShoppingCart()
Laptop=Product('Laptop', 35000)
Mouse=Product('Mouse', 3000)
cart.add_product(Laptop)
cart.add_product(Mouse)
print(len(cart.products))
cart.remove_product('Laptop')
cart.show_products()
cart.calculate_total()

