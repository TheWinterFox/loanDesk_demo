# LoanDesk
A command-line application for managing library inventories, reading-list requests, and lending operations. Built in Python using object-oriented design and JSON-based data persistence, LoanDesk supports both interactive workflows and automated batch processing.
Features
- Inventory management: Track owned, borrowed, and available book copies; register new titles and process returns.
- Request management: List and inspect reading-list requests with their required titles and quantities.
- Gap analysis: Identify missing copies that prevent a request from being fulfilled.
- Lending planning: Identify requests that can be fulfilled individually using current stock.
- All-or-nothing lending: Check stock availability for the entire request before lending any copies.
- Batch processing: Execute inventory updates from text files and generate success/error reports.
- Data persistence: Load configuration and data from JSON files and save inventory changes between sessions.
- Input validation: Handle invalid quantities, unknown commands, and file-related errors.
###
