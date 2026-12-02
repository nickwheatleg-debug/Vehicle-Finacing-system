# Vehicle-Finacing-system
Kingston Auto – Vehicle Financing System

Project Title
Vehicle Financing System: Automated Financing Approval System for Kingston Auto


Problem Statement
Kingston Auto is a used car dealership in Jamaica that has experienced a 67% increase in annual sales, according to the project brief. This growth has increased the number of financing applications that sales agents must process. Currently, agents manually calculate payment plans and determine whether customers qualify for vehicle financing. This approach is time-consuming, inefficient and susceptible to calculation errors.
The project was selected to demonstrate how automation can address operational inefficiencies in the automotive retail sector. Automating repetitive financial calculations can reduce administrative workloads, improve consistency and accelerate financing decisions. The intended users are Kingston Auto's sales agents and employees responsible for processing vehicle financing applications. Customers benefit indirectly from shorter waiting times and clearer payment information.

Program Description
The Vehicle Financing System is a Python command-line application that evaluates whether or not a customer is eligibility for vehicle financing using their financial information and selected payment plan. It calculates net monthly income, determines repayment terms and displays an approval or rejection decision.

Main Features of the Programme
•	Collects customer names, vehicle make, model, year and purchase cost.
•	Accepts monthly income, monthly expenses and credit scores between 300 and 850.
•	Calculates net monthly income by subtracting expenses from income.
•	Offers two financing options: Buyer's Terms and Credit Score Payment Plan.
•	Calculates monthly payments and repayment duration.
•	Displays approval or rejection results, including rejection reasons when available.
•	Generates a formatted vehicle sale receipt for approved applications.
•	Appends approved receipts and timestamps to vehicle_receipts.txt.

Financing Options

Option 1: Buyer's Terms
The customer's net monthly income is used as the monthly payment. The estimated repayment duration is calculated by dividing the vehicle cost by the monthly payment. The application is rejected if net income is zero or negative, or if repayment would exceed 72 months.

Option 2: Credit Score Payment Plan
The customer's credit score determines the repayment duration and credit rating:
Credit score	Rating	Repayment duration
750–850	Excellent	60 months
650–749	Good	48 months
550–649	Fair	36 months
300–549	Poor	24 months

The monthly payment is calculated by dividing the vehicle cost by the assigned repayment duration. The application is rejected if net monthly income is less than the required payment. These are project-specific rules, not actual lending standards.

Overall Program 
1.	Start the program and collect customer and vehicle details.
2.	Collect and validate numeric financial information and the credit score.
3.	Display the two payment options and accept the user's selection.
4.	Create Vehicle and ClientApplication objects.
5.	Evaluate the selected payment plan using its evaluate() method.
6.	If the application is rejected, display the result and terminate the program.
7.	If approved, generate and display a receipt, append it to the receipt file and record the approval in the session history.
8.	Display confirmation that the receipt was saved and terminate the program.
   
Programming Concepts Used

Functions and Methods
Functions divide the program into smaller, reusable components. main() coordinates the application; read_float() and read_int() collect numeric inputs; format_receipt() creates the receipt; save_receipt_to_file() stores it; and print_not_approved() displays unsuccessful application results. The evaluate() methods implement the financing calculations, while get_tier_info() identifies the appropriate credit score tier. This modular design separates responsibilities, promotes code reuse and improves readability, testing and maintainability.

Loops
The while True loops in read_float() and read_int() repeatedly request input until a valid value is entered. A for loop in get_tier_info() checks the credit score tiers from highest to lowest and returns the first matching duration and rating.

Conditionals
The program uses if, elif and else statements to select the financing plan, enforce credit score limits, evaluate affordability and determine approval status. Conditionals also control whether a credit rating appears on the receipt. An invalid payment option results in rejection rather than another prompt.

4Lists, Tuples and Dictionaries
The TIERS list contains tuples representing minimum credit scores, repayment durations and rating labels. Dictionaries store evaluation results, including approval status, payment amounts, duration and rejection reasons. The receipt_history list stores a dictionary for the approved transaction during the current execution. A separate list of text lines is joined to produce the formatted receipt.

Input Validation
The program converts financial inputs to floating-point numbers using read_float(). Credit scores are converted to integers using read_int() and must fall between 300 and 850. Invalid numeric entries trigger another prompt. The strip() method removes unnecessary surrounding whitespace from selected text inputs. The current implementation validates numeric format but does not enforce positive vehicle costs, non-negative income and expenses, valid vehicle years or non-empty names.

Exception Handling (try/except)
Both numeric input functions use try/except blocks to catch ValueError exceptions when a user enters text or an incompatible numeric format. Instead of terminating unexpectedly, the program displays an error message and allows the user to try again. File-writing errors are not currently caught by these handlers.

Object-Oriented Programming (OOP)
The program uses classes to organize data and behavior. Vehicle stores vehicle information, while ClientApplication stores customer and financial information and provides a calculated net_income property. PaymentPlan is an abstract base class that defines the required evaluate() method. BuyersTermsPlan and CreditScorePlan inherit from it and implement different approval rules. This demonstrates abstraction, inheritance and polymorphism, since either plan can be evaluated through the same method interface.

File Handling
The save_receipt_to_file() function uses pathlib.Path to open vehicle_receipts.txt in append mode with UTF-8 encoding. Append mode preserves previous receipts. The datetime module supplies a timestamp for each approved transaction. A with statement ensures that the file is closed after writing. Rejected applications are not saved. The receipt file is plain text and does not implement encryption or access controls.

How to Run the Program?

Requirements
•	Python 3.10 or newer.
•	A terminal or Python-compatible IDE.
•	No third-party packages are required; the program uses the standard library.
Open a terminal in the folder containing the Python file and run:
python "Vehicle Finacing System(1).py"
Follow the prompts to enter customer information and select a financing plan. Approved receipts are saved in the current working directory.
Example Transaction
Input	Example value
Client name	Alex Brown
Vehicle make	Toyota
Vehicle model	Corolla
Vehicle year	2020
Vehicle cost	2,400,000
Monthly income	180,000
Monthly expenses	100,000
Credit score	700
Payment option	2

Enter numeric amounts without commas. The expected net monthly income is $80,000. A credit score of 700 qualifies for the Good rating and a 48-month term. The required monthly payment is $50,000, so the application is approved and a receipt is saved.

Limitations and Future Enhancements
The current program processes one application per execution and does not include interest, deposits or additional financing fees. Future improvements could include stronger input validation, repeated application processing, file error handling, secure storage, authentication and a graphical user interface. These features are not implemented in the current version.

Conclusion
The Vehicle Financing System demonstrates the practical application of Python programming to a business problem. By integrating financial calculations, conditional decision-making, object-oriented programming and persistent receipt storage, the application provides a structured approach to evaluating financing requests at Kingston Auto. Although further development is necessary before commercial deployment, the system establishes a foundation for improving the efficiency and consistency of the dealership’s financing process.
