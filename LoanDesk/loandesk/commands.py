def execute_command(arguments, manager):
    
    """Interpret a command and execute the corresponding operation"""
    
    if not arguments:
        raise ValueError("No command provided!")

    command = arguments[0].strip().casefold()

    #-----
    """REQUEST COMMANDS"""
    if command == "request":
        #REQUEST LIST----------------------
        if len(arguments) == 2 and arguments[1].casefold() == "list":
            lines = []

            for number, request in enumerate(manager.requests, start=1):
                lines.append(f"{number}. {request.name}")
            
            result = "\n".join(lines)
            return result 
        #REQUEST VEIW------------------
        if len(arguments) == 3 and arguments[1].casefold() == "view":
            request_name = arguments[2]

            
            for request in manager.requests:
                if request.name.strip().casefold() == request_name.strip().casefold():
                    requests_lines = [f"Request: {request.name}","Books:"]
                    
                    for title, quantity in request.books.items():
                        requests_lines.append(f"- {title}: {quantity}")

                    return "\n".join(requests_lines)
            raise ValueError("Request name not found")    

        #REQUEST GAP
        if len(arguments) == 3 and arguments[1].strip().casefold() == "gap":
            request_name = arguments[2]

            missing_books = manager.gap(request_name)

            if missing_books == {}:
                return f"No missing copies for '{request_name}'."

            lines = [f"Missing copies for '{request_name}':"]

            for title, quantity in missing_books.items():
                lines.append(f"- {title}: {quantity}")

            return "\n".join(lines)

        #REQUEST LEND
        if len(arguments) == 3 and arguments[1].strip().casefold() == "lend":
            request_name = arguments[2]

            missing_books = manager.gap(request_name)

            if missing_books:
                lines = [f"Cannot lend '{request_name}'. Missing copies:"]

                for title, quantity in missing_books.items():
                    lines.append(f"- {title}: {quantity}")

                raise ValueError("\n".join(lines))
            

            manager.lend_request(request_name)
            manager.save_holdings()

            return f"Successfully lent '{request_name}'. Holdings have been updated."


    #----
    """COMMAND PLAN"""
    if command == "plan":
        if len(arguments) != 1:
            raise ValueError("Invalid argumetns for plan!")

        available_requests = manager.plan()

        if available_requests == []:
            return "No request can be lent with the current shelves."

        lines = ["Requests the desk can lend:"]

        for request_name in available_requests:
            lines.append(f"- {request_name}")

        return "\n".join(lines) 

    #---
    """BOOKS COMMANDS"""
    if command == "books":

        #BOOKS ADD
        if len(arguments) == 4 and arguments[1].strip().casefold() == "add":
            title = arguments[2]
            quantity = int(arguments[3])

            manager.holdings.add(title, quantity)
            manager.save_holdings()

            return f"Successfully added {quantity} of '{title}'."

        #BOOKS RETURN

        if len(arguments) == 4 and arguments[1].strip().casefold() == "return":
            title = arguments[2]
            quantity = int(arguments[3])

            manager.holdings.return_books(title, quantity)
            manager.save_holdings()

            return f"Successfully returned {quantity} of '{title}'."

        #BOOKS PROCESS
        if len(arguments) == 3 and arguments[1].strip().casefold() == "process":
            filepath = arguments[2]

            process_batch(filepath, manager)

            return "Batch processing complete. Report generated" 
        
                   
    raise ValueError("Unknown command!")

#BATCH PROCESSING-----

def process_batch(filepath, manager):
    if manager.report_path is None:
        raise ValueError("Report path is not set!")

    report_lines = []

    with open(filepath, "r", encoding="utf-8") as file:

        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                parts = line.split()

                if len(parts)<3:
                    raise ValueError("Incomplete batch command")

                operation = parts[0].casefold()
                title = " ".join(parts[1:-1])

                #removing quote mark
                if title.startswith('"') and title.endswith('"'):
                    title = title[1:-1]
                elif title.startswith('"') or title.endswith('"'):
                    raise ValueError("Unmatched quotation marks")

                title = title.strip()

                if not title:
                    raise ValueError("Book title is missing")

                if operation not in ("add","return"):
                    raise ValueError(f"Unknown command '{parts[0]}'")

                quantity = int(parts[-1])

                if operation == "add":
                    manager.holdings.add(title, quantity)

                elif operation == "return":
                    manager.holdings.return_books(title, quantity)

                report_lines.append(f"SUCCESS: {line}")

            except ValueError as error:
                report_lines.append(f"ERROR: {line} - {error}")

        """report writing"""
        with open(manager.report_path, "w", encoding="utf-8") as file:
            file.write("\n".join(report_lines))

        """saving holdings after operations"""
        manager.save_holdings()



