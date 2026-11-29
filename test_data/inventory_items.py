from enum import Enum


class ItemsInventory(Enum):

    backpack = "Sauce Labs Backpack", "29.99", ""
    bike_light = "Sauce Labs Bike Light", "9.99", ""
    bolt_t_shirt = "Sauce Labs Bolt T-Shirt", "15.99", ""
    fleece_jacket = "Sauce Labs Fleece Jacket", "49.99", ""
    labs_onesie = "Sauce Labs Onesie", "7.99", ""


    def __init__(self, title, price, disc):
        self.title = title
        self.price = price
        self.disc = disc