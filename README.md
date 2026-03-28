# 🛒 Inventory Product Record

## 📄 Description
This project is a command-line application that allows store owners to quickly record a product sale by entering its name, quantity, and unit price. The program then calculates the total cost and displays a clear summary in the console.
This project is a tool built for small store owners who need a fast and organized way to register product sales without any prior technical knowledge.
The objective of this project is to apply fundamental programming concepts such as variables, data type conversion, input validation, and console output.

## Process and Analysis
First, we analyzed the problem and the customer's needs. In this case, we took as a reference the owner of a typical store, who said that it was difficult to quickly capture and calculate sales information because he collected it by hand on paper.

Once the needs were identified, a flowchart was developed to organize and help understand the logic of what our system would be.

## Flowchart for the Inventory Record System
<img width="440" height="1408" alt="REVIEW 1" src="https://github.com/user-attachments/assets/6537d625-41b6-4e56-acc8-3efbd6a7b149" />


Subsequently, we proceeded to create the code that would help us make the client's requests functional.

## How it works
The code runs sequentially in a single file with no functions. It is divided into three main phases:

1. **Data Input**
The user is asked to enter the product name (string), the quantity sold (int), and the unit price (float). Each numeric field is validated inside a while loop using try/except — if the user enters an invalid or non-positive value, an error message is shown and the input is requested again.

2. **Total Cost Calculation**
Once the data has been validated, the program calculates the total cost by multiplying the unit price by the quantity and stores the result in the variable total. This operation only runs after all inputs are confirmed valid.

3. **Results Display**
The program uses print() to show all the information in a single formatted line:
Product: Pencil | Price: 500.0 | Quantity: 3 | Total: 1500.0

## Status
> This project is currently running and working as a fully functional solution for small business owners
