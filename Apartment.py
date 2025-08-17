class Apartment: 
    def __init__(self, view): 
        self.price = 0.0
        self.view = view

    def get_price(self): 
        return self.price

    def set_price(self, price):
        self.price = price

    def get_view(self): 
        return self.view 

    def set_view(self, view):
        self.view = view 

        
    