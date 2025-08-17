from Apartment import Apartment
from StudioApartment import StudioApartment
from FamilyApartment import FamilyApartment
from ApartmentListing import ApartmentListing

class ListingQueue:
    def __init__(self): 
        self.heap_list = [0]
        self.current_size = 0 

    def add_listing(self, apartment_listing):
        self.heap_list.append(apartment_listing)
        self.current_size += 1
        self.perc_up(self.current_size)

    def perc_up(self, j):
        while j // 2 > 0: 
            if self.heap_list[j].get_date() < self.heap_list[j //2].get_date():
                swap = self.heap_list[j //2]
                self.heap_list[j // 2] = self.heap_list[j]
                self.heap_list[j] = swap
            j = j // 2

    def perc_down(self, j): 
        while (j * 2) <= self.current_size:
            minchild = self.min_child(j)
            if self.heap_list[j].get_date() > self.heap_list[minchild].get_date(): 
                swap = self.heap_list[j]
                self.heap_list[j] = self.heap_list[minchild]
                self.heap_list[minchild] = swap
            j = minchild
    
    def min_child(self, j):
        if j * 2 + 1 > self.current_size:
            return j * 2
        else: 
            if self.heap_list[j*2].get_date() < self.heap_list[j * 2 + 1].get_date(): 
                return j * 2
            else:
                return j * 2 + 1
            
    def process_next_listing(self): 
        if self.current_size == 0:
            return ""
        
        root = self.heap_list[1]
        if self.current_size > 1:
            self.heap_list[1] = self.heap_list.pop()
            self.current_size -= 1
            self.perc_down(1)
        else: 
            self.heap_list.pop()
            self.current_size -= 1
        return root.info()

            


        