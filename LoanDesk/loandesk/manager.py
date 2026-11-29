"""Coordinate lending operations and JSON files management"""


import json
from pathlib import Path

from loandesk.models import Request, Holdings


class LoanDeskManager:
    """Manage books requests, lending operations, inventory storage-"""
    def __init__(self, requests, holdings, holdings_path=None, report_path=None):
        self.requests = requests
        self.holdings = holdings
        self.holdings_path = holdings_path
        self.report_path = report_path


    def gap(self, request_name):
        """return the missing book quantites for a give request"""

        for request in self.requests:
            if request.name.strip().casefold() == request_name.strip().casefold():
                missing_books = {}

                for title, quantity in request.books.items():
                    available = self.holdings.available(title)
                    missing = quantity - available

                    if missing > 0:
                        missing_books.update({title: missing})
                return missing_books           

        raise ValueError("request name not found!")  


    def plan(self):
        """list requests that can be fulfilled with current stock"""

        available_request = []
        for request in self.requests:
            if self.gap(request.name) == {}:
                 available_request.append(request.name)
        return available_request


    def lend_request(self, request_name):
        """lend an entire request only if all required books are in stock"""

        for request in self.requests:
            if request.name.strip().casefold() == request_name.strip().casefold():
                if self.gap(request_name) != {}:
                    raise ValueError("Not enough books available to fulfill request!")
                else:
                    for title, quantity in request.books.items():
                        self.holdings.lend(title, quantity)
                    return True

        raise ValueError("Request not found!") 

    def save_holdings(self):
        """save the current inventory to JSON file"""

        if self.holdings_path is None:
                raise ValueError("Holdings file path is not correctly set!")
        
        try:
            with open(self.holdings_path, "w", encoding="utf-8") as file:
                json.dump(self.holdings.books,file,indent=4,ensure_ascii=False)
        
        except OSError as error:
            # Raise an OSError and explain what file couldn't be saved
            raise OSError(f"{self.holdings_path} could not be saved!") from error #preserve orignal exception as the cause of the nwe one
        




def load_manager(config_path="config.json"):
    """ load setted JSON files and build LoandDeskManager"""

    config_path = Path(config_path).resolve()  ###

    #loading json files with our own function handlig errors
    config = load_json(config_path)  #defined below this function

    requests_path = config_path.parent / config["request_file"]      #builds a complete file path in the same directory as config
    holdings_path = config_path.parent / config["holdings_file"]    # .parent() -> extract folder containing config
    report_path = config_path.parent / config["report_file"]        # " / " join  the paths to get target file


    
    requests_file = load_json(requests_path)
    holdings_file = load_json(holdings_path)


    #Check if the load is actually list or dic
    if not isinstance(requests_file, list):
        raise ValueError("Requests must be a list!")

    for item in requests_file:
        if not isinstance(item, dict):
            raise ValueError("Invalid request entry!")

        if not isinstance(item.get("name"), str):
            raise ValueError("Request name must be a string!")

        if not isinstance(item.get("books"), dict):
            raise ValueError("Request books must be a dictionary!")

    if not isinstance(holdings_file, dict):
        raise ValueError("Holdings must be a dictionary!")


    requests_list = []

    for item in requests_file:
        request = Request(item["name"], item["books"])
        requests_list.append(request)

    holdings = Holdings(holdings_file)   

    return LoanDeskManager(requests_list, holdings, holdings_path, report_path)


def load_json(path):
    """handling missing / corrupted json files (checking)"""

    try:
        with open(path, "r",encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        raise FileNotFoundError(f"Required file not found: {path}")
    except json.JSONDecodeError:
        raise ValueError(f"invalid Json format this file {path}")
    