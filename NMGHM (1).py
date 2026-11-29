# -----------------------------------------------------------------#
# ---------------- Project: NMGHM , Course : AII108 ----------------#
# -----------------------------------------------------------------#
# ---------------- Group : NMGHM - Mini E-commerce System ---------#
# -----------------------------------------------------------------#
# Members :
# - Mahmoud Alnabeeh - 20255415 - #
# - Nagham Taha - 20255156 - #
# - Malak Farghawi - 20255161 - #
# - George Maamary - 20255511 - #
# - Hasan Artöm Avcı - 20251274 - #
# -----------------------------------------------------------------#

# Mahmoud Alnabeeh - 20255415 - #

# products.py

# 1. Product class (Core Foundation)

class Product:

    def __init__(self, name, price, product_id):
        self.name = name
        self.price = price
        self.product_id = product_id

    # 2. Data validation
    def validate(self):

        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Product name cannot be empty.")

        if (isinstance(self.price, bool)
                or not isinstance(self.price, (int, float))
                or self.price < 0):
            raise ValueError("Price must be a non-negative number.")

        if not isinstance(self.product_id, str) or not self.product_id.strip():
            raise ValueError("Product ID cannot be empty.")

        return True

    # Display product information
    def display_info(self):
        
        self.validate()
        return (
            f"Name: {self.name}\n"
            f"Price: {self.price}\n"
            f"Product ID: {self.product_id}"
        )


# 3. Book class using inheritance
class Book(Product):

    def __init__(self, name, price, product_id):
        super().__init__(name, price, product_id)


# 4. Toy class using inheritance
class Toy(Product):

    def __init__(self, name, price, product_id):
        super().__init__(name, price, product_id)

# Nagham Taha - 20255156 - #

# Catalog class is responsible for managing products,
# displaying them, searching by ID or name, and classifying them into books and toys.
class Catalog:

    def __init__(self,products):

        self.products = products

    def display_products(self):

        for product in self.products :

            print(product.display_info())

    # Searches for a product using its ID.
    def search_by_id(self, product_id):

        for product in self.products:

            if product.product_id == product_id:

                return product
       
        return None
    # Searches for a product using its name.
    def search_by_name(self, product_name):

        for product in self.products:

            if product.name == product_name:

                return product
        
        return None
    # Displays only products that belong to the Book class.
    def display_books(self):

        for product in self.products:

            if isinstance(product, Book):

                print(product.display_info())
    # Displays only products that belong to the Toy class.
    def display_toys(self):

        for product in self.products:

            if isinstance(product, Toy):

                print(product.display_info())
# Inventory class is responsible for managing product quantities
# and keeping track of available stock.
class Inventory:

    def __init__(self, catalog):

        self.catalog = catalog

        self.stock = {}
    # Adds new quantities to the inventory after checking that
    # the product exists and the entered quantity is positive.
    def add_stock(self, product_id, quantity):
        
        if product_id not in [product.product_id for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")
         
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        
        if product_id in self.stock:
            self.stock[product_id] += quantity
        
        else:
            self.stock[product_id] = quantity

    # Removes quantities from the inventory after checking that
    # enough stock is available and the quantity is valid
    def remove_stock(self, product_id, quantity):

        
        if product_id not in [product.product_id for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")

        
        if product_id not in self.stock:
            raise ValueError("Product not found in inventory.")

        
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        
        if quantity > self.stock[product_id]:
            raise ValueError("Not enough stock available.")

        
        self.stock[product_id] -= quantity
    # Returns the available quantity of a product.
    # Returns 0 if the product has no stock recorded
    def get_stock(self, product_id):
        if product_id not in [product.product_id for product in self.catalog.products]:
            raise ValueError("Product not found in catalog.")
        if product_id not in self.stock:
            return 0

        return self.stock[product_id]


