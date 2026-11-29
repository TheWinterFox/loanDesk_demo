# LoanDesk
A command-line application for managing library inventories, reading-list requests, and lending operations. Built in Python using object-oriented design and JSON-based data persistence, LoanDesk supports both interactive workflows and automated batch processing.
## Features
- Inventory management: Track owned, borrowed, and available book copies; register new titles and process returns.
- Request management: List and inspect reading-list requests with their required titles and quantities.
- Gap analysis: Identify missing copies that prevent a request from being fulfilled.
- Lending planning: Identify requests that can be fulfilled individually using current stock.
- All-or-nothing lending: Check stock availability for the entire request before lending any copies.
- Batch processing: Execute inventory updates from text files and generate success/error reports.
- Data persistence: Load configuration and data from JSON files and save inventory changes between sessions.
- Input validation: Handle invalid quantities, unknown commands, and file-related errors.
# Technologies
Python · Object-oriented programming · CLI · JSON · File I/O
The application uses Python's standard library, including `sys`, `json` and `pathlib`.
# Project structure
```
LoanDesk/ 
├── main.py                  # Entry point and interactive command parser
├── config.json              # Data and report file paths
├── batch_comm.txt           # Example batch commands
├── loandesk/
│   ├── __init__.py
│   ├── models.py            # Request and Holdings classes
│   ├── manager.py           # Lending logic and JSON persistence
│   └── commands.py          # Command dispatch and batch processing
├── data/
│   ├── requests.json        # Reading-list requests
│   └── holdings.json        # Inventory and borrowed-copy counts
├── reports/                 # Generated batch reports
├── .gitignore
└── README.md
```

# Getting started
## Requirements:
Python 3 (3.10  or newer recommended).No third-party runtime dependencies are required.
## Running the app:
Clone the repository and run the application from it's root directory:
```
git clone https://github.com/TheWinterFox/LoanDesk.git
cd LoanDesk
python main.py plan
```
Make sure `config.json` points to valid JSON input files and that the report directory exists. If your system uses `python3`, substitute it for `python` in the commands below.

## Interactive mode
```
python main.py manage
````
Enter commands at the prompt
```
> request list
> plan
> request gap "Monday Seminar"
> exit
```
## Single-command mode
```
python main.py request list
python main.py request view "Monday Seminar"
python main.py request gap "Monday Seminar"
python main.py plan
```
The application executes the requested operation and exits. Example titles and request names must exists in your input data where required.
## Command reference

| Command | Description |
| --- | --- |
| `manage` | Start an interactive sesssion. |
| `request list` | 	List reading-list requests. |
| `request view "name"` |	Display the books required by a request. |
| `request gap "name"` | 	Report missing book quantities. |
| `request lend "name"` | Lend a complete request if sufficient copies exist. |
| `plan` | List individually fulfillable requests. |
| `books ad "title" 3` | Acquire three copies of a book. |
| `books return "title" 2` | Return two borrowed copies. |
| `books process batch_comm.txt` | Execute batch inventory updates. |
| `exit` | Save holdings and exit interactive mode. |
---
Prefix commands with `python main.py` when using single-command mode(except `exit`, which is interative only). Commands and title/request matching are case-sensitive.
## How it works
Available stock is calculated as:
```
available copies = total copies - borrowed copies
```
For example, if the library owns five copies of a title and three are borrowed, two copies remain available. A request for three copies has a shortage of one copy. LoanDesk identifies this gap before modifying the inventory.
The application separates domain models, lending logic, command handling, and the entry point. The `LoanDeskManager` coordinates requests and holdings, while the `Holdings` class handles inventory operations and validation. The `plan` command checks each request independently against current inventory; it does not reserve stock or optimize a combined lending schedule.
## Batch processing
A batch file contains one inventory operation per line:
```
ADD "Hamlet" 3
RETURN "Dune" 1
ADD "The Little Prince" 2
```
Run it with:
`python main.py books process batch_comm.txt`
Operation are processed sequentially. Invalid lines are reported without stopping subsequent operations. The resulting report is written to the path configured in `config.json`.
## Data configuration
```
{
  "request_file": "data/requests.json",
  "holdings_file": "data/holdings.json",
  "report_file": "reports/report.txt"
}
```
Inventory changes modify the configured holdings file. Use sample data when testing the application.

### Scope
LoanDesk was developed as part of the Computer Science BSc program at Eötvös Loránd University (ELTE). It focuses on inventory counts and lending workflows rather than patron accounts, due dates, or fines.

### Author
Gerardo Gabriel Ruiz Soto [GitHub](https://github.com/TheWinterFox)

