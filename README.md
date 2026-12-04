# Restaurant Ordering and Inventory Management System

## Overview
The program simulates a restaurant system that allows users to place orders, check inventory availability, update stock, and calculate total cost. It demonstrates Python concepts such as functions, loops, conditionals, dictionaries, file handling, and error handling. It also creates a sales graph to analyse performance.
## Features
- Interactive command-line ordering system
- Automated ingredient availability checks
- Automatic inventory updates
- Order cost and tax calculations
- Estimated preparation times
- CSV-based data storage
- Sales reporting and visualisation
- Error handling and input validation

## Technologies Used
- Python
- Matplotlib
- Object-Oriented Programming (OOP)
- CSV File Handling
- Classes and Inheritance
- Lists and Dictionaries

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the program:

```bash
python main.py
```

## Project Files

| File | Description |
|---|---|
| main.py | Main Python program |
| menu.csv | Restaurant menu data |
| inventory.csv | Ingredient inventory |
| sales_log.csv | Customer transaction records |
| sales_report.png | Sales visualization |
| requirements.txt | Project dependencies |

## Program Demonstration

### Customer Ordering Interface

The interactive command-line interface allows customers to browse the restaurant menu, select multiple items, and calculate their total order cost, including tax.

![Ordering Interface](order_demo.png)

### Sales Transaction Records

Completed orders are recorded in a CSV file containing customer details, purchased items, subtotal, tax, total cost, and estimated preparation time.

![Sales Transaction Records](sales_log_demo.png)

### Inventory Validation

The system checks ingredient availability before accepting an order. In this example, a Burger order is rejected because buns are out of stock, demonstrating automated inventory validation.

![Inventory Validation](inventory_demo.png)


## Sample Sales Report

![Sales Report](sales_report.png)

## Future Improvements
- Interactive graphical user interface
- Automated low-stock alerts
- SQL database integration
- Revenue analytics dashboard
- Machine learning-based demand forecasting


