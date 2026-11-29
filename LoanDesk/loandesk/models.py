
"""Define the request and inveinty of models for Loandesk"""


#----MODEL REQUEST----

"""Named request and its required book"""

class Request:
    def __init__(self, name, books):
        self.name = name
        self.books = books

#----MODEL HOLDINGS----


class Holdings:
    """Manage the total and borrowed copies of the library books"""

    def __init__(self, books):
        self.books = books

    def available(self, title):
        """Check if there are copies available for lending"""

        for name, data in self.books.items():
            if title.strip().casefold() == name.strip().casefold():
                available = data["copies"] - data["borrowed"]

                return available

        return 0

    def add(self, title, quantity):
        """add copies to an existing title or register a new one"""

        if not title.strip():
            raise ValueError("Book title cannot be empty!")

        if type(quantity) is not int:
            raise ValueError("Number of books must be an Integer!")

        if quantity <= 0:
            raise ValueError("Cannot add negative number of books!")
        

        for name, data in self.books.items():
            if name.strip().casefold() == title.strip().casefold():
                data["copies"] += quantity
                return 
            
        self.books.update({title :{ "copies" : quantity, "borrowed" : 0}})


    def return_books(self, title, quantity):
        """Reduce borrowed copies, reject invalid returns"""

        if type(quantity) is not int:
            raise ValueError("Number of books must be an Integer!")

        if quantity <= 0:
            raise ValueError("Cannot return a negative number of Books!")

        for name, data in self.books.items():
            if name.strip().casefold() == title.strip().casefold():
                if quantity > data["borrowed"]:
                    raise ValueError("cannot return more books than borrowed")

                data["borrowed"] = data["borrowed"] - quantity
                return 
            
        raise ValueError("Book Title not registerd in this loandesk\nit cannot be returned here!")

    def lend(self, title, quantity):
        """lend copies of a title is there are enough in stock """


        if type(quantity) is not int:
            raise ValueError("Number of books must be an Integer!")
        
        if quantity <= 0:
            raise ValueError("Cannot lend negative number of books!")

        
        for name, data in self.books.items():
            if name.strip().casefold() == title.strip().casefold():
                
                available = data["copies"] - data["borrowed"]

                if available < quantity:
                    raise ValueError("Not enough copies on the shelf")

                data["borrowed"] += quantity
                return 

        raise ValueError("Book not found!")
        
