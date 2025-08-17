from Apartment import Apartment 
from StudioApartment import StudioApartment
from FamilyApartment import FamilyApartment
from ApartmentListing import ApartmentListing
from ListingQueue import ListingQueue

#apartmentClass
def test_apartment(): 
    apartment = Apartment("C")
    assert apartment.get_view() == "C"
    assert apartment.get_price() == 0.0

    apartment.set_view("P")
    assert apartment.get_view() == "P"

    apartment.set_price(3000)
    assert apartment.get_price() == 3000

#StudioApartmentClass
def test_init(): 
    studioapt = StudioApartment("P")
    assert studioapt.get_view() == "P"
    assert studioapt.get_price() == 1500
    assert studioapt.amenities == []

    studioapt = StudioApartment("C")
    assert studioapt.get_view() == "C"
    assert studioapt.get_price() == 1200
    assert studioapt.amenities == []

    studioapt = StudioApartment ("L")
    assert studioapt.get_view() == "L"
    assert studioapt.get_price() == 1800
    assert studioapt.amenities == []

    studioapt_none = StudioApartment("None")
    assert studioapt_none.get_view() == "None"
    assert studioapt_none.get_price() == 1000
    

    studioapt.add_amenity("balcony/patio")
    assert studioapt.get_price() == 1880.00

    studioapt.add_amenity("dishwasher")
    assert studioapt.get_price() == 1960.00
    assert studioapt.amenities == ["balcony/patio", "dishwasher"]
    
    feature = """\
STUDIO APARTMENT
View: L
Amenities:
\t+ balcony/patio
\t+ dishwasher
Price: $1960.00
"""
    assert studioapt.get_apartment_details() == feature

def test_add_amenity(): 
    studioapt = StudioApartment("C")
    studioapt.add_amenity("balcony/patio")
    assert "balcony/patio" in studioapt.amenities
    assert studioapt.get_price() == 1250.75

    studioapt.add_amenity("dishwasher")
    assert "dishwasher" in studioapt.amenities
    assert studioapt.get_price() == 1301.50

    studioapt_p = StudioApartment("P")
    studioapt_p.add_amenity("balcony/patio")
    assert studioapt_p.get_price() == 1560.50

    studioapt_1 = StudioApartment("L")
    studioapt_1.add_amenity("balcony/patio")
    assert studioapt_1.get_price() == 1880.00


#FamilyApartemntClass
def test_family_apartment(): 
    famapt = FamilyApartment("L", "Modern")
    assert famapt.get_view() == "L"
    assert famapt.get_price() == 3500
    assert famapt.layout == "Modern"

    famapt = FamilyApartment("P", "Traditional")
    assert famapt.get_view() == "P"
    assert famapt.get_price() == 3000
    assert famapt.layout == "Traditional"

    famapt = FamilyApartment("C", "Modern")
    assert famapt.get_view() == "C"
    assert famapt.get_price() == 2500

    famapt.set_view("P")
    assert famapt.get_view() == "P"
    famapt.set_price(4000)
    assert famapt.get_price() == 4000

    features = """\
FAMILY APARTMENT
View: P
Layout: Modern
Price: $4000.00
"""
    assert famapt.get_apartment_details() == features


#ApartmentListingClass
def test_apartment_listing(): 
    studioapt = StudioApartment("C")
    famapt = FamilyApartment("P", "Traditional")
    listing = ApartmentListing(20240202)
    assert listing.get_date() == 20240202
    assert listing.apartments == []

    listing.add_apartment(studioapt)
    listing.add_apartment(famapt)
    assert listing.apartments == [studioapt, famapt]

    features = """\
***
Date of Viewing: 20240202
STUDIO APARTMENT
View: C
Amenities:
Price: $1200.00

----
FAMILY APARTMENT
View: P
Layout: Traditional
Price: $3000.00

----
TOTAL APARTMENT LISTING PRICE: $4200.00
***
"""
    assert listing.info() == features

def test_listing_queue(): 
    listing1 = ApartmentListing(20240416)
    studioapt1 = StudioApartment("P")


#ListingQueue 
def test_init_(): 
    listingQueue = ListingQueue()
    assert listingQueue.heap_list == [0]
    assert listingQueue.current_size == 0

def test_add_listing(): 
    listingQueue = ListingQueue()

    list1 = ApartmentListing(20240416)
    studioapt1 = StudioApartment("P")
    list1.add_apartment(studioapt1)
    listingQueue.add_listing(list1)
    assert listingQueue.current_size == 1
    assert listingQueue.heap_list[1] == list1
    
    list2 = ApartmentListing(20240116)
    studioapt2 = StudioApartment("L")
    list2.add_apartment(studioapt2)
    listingQueue.add_listing(list2)
    assert listingQueue.current_size == 2
    assert listingQueue.heap_list[1] == list2


def test_perc_up(): 
    listingQueue = ListingQueue()
    listing1 = ApartmentListing(20240416)
    listing2 = ApartmentListing(20240116)
    listing3 = ApartmentListing(20240415)
    listing4 = ApartmentListing(20240216)

    listingQueue.add_listing(listing1)
    listingQueue.add_listing(listing2)
    listingQueue.add_listing(listing3)
    listingQueue.add_listing(listing4)

    assert listingQueue.heap_list[1] == listing2  
    assert listingQueue.heap_list[2] == listing4
    assert listingQueue.heap_list[3] == listing3
    assert listingQueue.heap_list[4] == listing1

def test_perc_down():
    listingQueue = ListingQueue()

    listing1 = ApartmentListing(20240416)
    listing2 = ApartmentListing(20240116)
    listing3 = ApartmentListing(20240417)
    listing4 = ApartmentListing(20240216)

    sa1 = StudioApartment("P")
    sa2 = StudioApartment("L")
    sa3 = StudioApartment("C")
    fa1 = FamilyApartment("L", "Modern")

    listing1.add_apartment(sa1)
    listing2.add_apartment(sa2)
    listing3.add_apartment(sa3)
    listing4.add_apartment(fa1)

    listingQueue.add_listing(listing1)
    listingQueue.add_listing(listing2)
    listingQueue.add_listing(listing3)
    listingQueue.add_listing(listing4)

    listingQueue.process_next_listing()

def test_min_child():
    listingQueue = ListingQueue()
    
    studioa1 = StudioApartment("P")
    studioa2 = StudioApartment("L")
    studioa3 = StudioApartment("C")
    fama1 = FamilyApartment("L", "Modern")
    fama2 = FamilyApartment("C", "Open")

    listing1 = ApartmentListing(20240417)
    listing2 = ApartmentListing(20240116)
    listing3 = ApartmentListing(20240416)
    listing4 = ApartmentListing(20240216)
    listing5 = ApartmentListing(20240516)
    listing6 = ApartmentListing(20240616)

    listing1.add_apartment(studioa1)
    listing2.add_apartment(studioa2)
    listing3.add_apartment(studioa3)
    listing4.add_apartment(fama1)
    listing5.add_apartment(fama2)
    listing6.add_apartment(studioa1)

    listingQueue.add_listing(listing4)
    listingQueue.add_listing(listing1)
    listingQueue.add_listing(listing3)
    listingQueue.add_listing(listing5)
    listingQueue.add_listing(listing6)
    listingQueue.add_listing(listing2)

    
    
    assert listingQueue.process_next_listing() == listing2.info()


def test_process_next_listing():
    listingQueue = ListingQueue()

    listing1 = ApartmentListing(20240115)
    listing2 = ApartmentListing(20240215)
    listing3 = ApartmentListing(20240417)

    
    studioa1 = StudioApartment("P")
    studioa2 = StudioApartment("L")
    fama1 = FamilyApartment("C", "Modern")
    fama2 = FamilyApartment("P", "Spacious")

    
    listing1.add_apartment(studioa1)
    listing2.add_apartment(fama1)
    listing3.add_apartment(fama2)

    
    listingQueue.add_listing(listing1)
    listingQueue.add_listing(listing2)
    listingQueue.add_listing(listing3)

    
    assert listingQueue.process_next_listing() == listing1.info()
    assert listingQueue.process_next_listing() == listing2.info()
    assert listingQueue.process_next_listing() == listing3.info()
    assert listingQueue.process_next_listing() == ""








                                




