from Apartment import Apartment

class StudioApartment(Apartment):
    def __init__(self, view):
        super().__init__(view)
        self.amenities = []

        if view == 'C':
            self.price = 1200
        elif view == 'P':
            self.price = 1500
        elif view == 'L':
            self.price = 1800
        else:
            self.price = 1000

    def add_amenity(self, amenity):
        self.amenities.append(amenity)
        if self.view == 'C':
            self.price += 50.75
        elif self.view == 'P':
            self.price += 60.50
        elif self.view == 'L':
            self.price += 80.00

    def get_apartment_details(self):
        str_amenities = ""
        for amenity in self.amenities:
            str_amenities += f"\t+ {amenity}\n"

        if str_amenities:
            str_amenities = f"Amenities:\n{str_amenities}"
        else:
            str_amenities = "Amenities:\n"

        return (
            "STUDIO APARTMENT\n"
            f"View: {self.view}\n"
            f"{str_amenities}"
            f"Price: ${self.price:.2f}\n"
        )



        