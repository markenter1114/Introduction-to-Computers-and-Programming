catalog = {}

class LibraryItem:
    def __init__(self, barcode, title, borrower = None):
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

while True:
    parts = input().split(maxsplit=2)

    if parts[0] == "ADD":
        item = LibraryItem(parts[1], parts[2])
        item.add_to_catalog()
    elif parts[0] == "BORROW":
        item = catalog[parts[1]]
        print(item.borrow(parts[2]))
    elif parts[0] == "RETURN":
        item = catalog[parts[1]]
        print(item.return_item())
    elif parts[0] == "STATUS":
        item = catalog[parts[1]]
        item.status()
    elif parts[0] == "END":
        break
