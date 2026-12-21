catalog = {}

class LibraryItem:
    def __init__(self, type, barcode, title, borrower = None):
        self.type = type
        self.barcode = barcode
        self.title = title
        self.borrower = borrower

    @property
    def available(self):
        if self.borrower is None:
            return True
        else:
            return False

    def add_to_catalog(self):
        catalog[self.barcode] = self
        print("OK")

    def borrow(self, student):
        if self.available:
            self.borrower = student
            return True
        else:
            return False

    def return_item(self):
        if not self.available:
            self.borrower = None
            return True
        else:
            return False

    def status(self):
        if self.available:
            print("Available")
        else:
            print(self.borrower)

    def due_day(self, day):
        return day + 14

class Book(LibraryItem):
    pass

class Charger(LibraryItem):
    def due_day(self, day):
        return day + 1

while True:
    parts = input().split(maxsplit=3)

    if parts[0] == "ADD":
        if parts[1] == "BOOK":
            item = Book(parts[1], parts[2], parts[3])
        elif parts[1] == "CHARGER":
            item = Charger(parts[1], parts[2], parts[3])
        item.add_to_catalog()
    elif parts[0] == "BORROW":
        item = catalog[parts[1]]
        if item.borrow(parts[2]):
            print(item.barcode, "DUE", item.due_day(int(parts[3])))
        else:
            print(item.barcode, "UNAVAILABLE")
    elif parts[0] == "RETURN":
        item = catalog[parts[1]]
        print(item.return_item())
    elif parts[0] == "STATUS":
        item = catalog[parts[1]]
        item.status()
    elif parts[0] == "END":
        break