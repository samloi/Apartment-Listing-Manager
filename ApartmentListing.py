from Apartment import Apartment
from StudioApartment import StudioApartment
from FamilyApartment import FamilyApartment

class ApartmentListing:
    def __init__(self, date):
        self.date = date
        self.apartments = []

    def get_date(self):
        return self.date

    def add_apartment(self, apartment):
        self.apartments.append(apartment)

    def info(self):
        apartment_details = []
        price_total = 0

        for apartment in self.apartments:
            apartment_details.append(apartment.get_apartment_details())
            price_total += apartment.get_price()

        details_apartment = "\n----\n".join(apartment_details)
        if details_apartment:
            details_apartment += "\n----"

        return (
            "***\n"
            f"Date of Viewing: {self.date}\n"
            f"{details_apartment}\n"
            f"TOTAL APARTMENT LISTING PRICE: ${price_total:.2f}\n"
            "***\n"
        )