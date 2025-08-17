from Apartment import Apartment

class FamilyApartment(Apartment):
    def __init__(self, view, layout):
        super().__init__(view)
        self.layout = layout

        if view == 'C':
            self.price = 2500
        elif view == 'P':
            self.price = 3000
        elif view == 'L':
            self.price = 3500

    def get_apartment_details(self):
        return (
            "FAMILY APARTMENT\n"
            f"View: {self.view}\n"
            f"Layout: {self.layout}\n"
            f"Price: ${self.price:.2f}\n"
        )




