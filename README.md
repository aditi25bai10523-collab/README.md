# PROJECT TITLE
Category-wise Price comparator
# PROBLEM OVERVIEW
Prices of the same product vary across different online stores.
Users often waste time checking each website individually.
This project compares prices across multiple stores and helps the user find the best deal easily.
# OBJECTIVES
1. To compare product prices across simulated e-commerce stores
2. To display all store prices for transparency
3. To identify the store offering the lowest price
4. To calculate the savings for the user
# TOOLS AND TECHNOLOGIES USED
Programming language: Python 
Concepts:
1. Dictionaries
2. Loops
3. Conditional Statement
4. Modular programming
#  REQUIREMENTS
User input:
Product name (e.g., mobile, laptop, headphones)
Stored Data.
Predefined price lists for stores like:
1. Amazon
2. Flipkart
3. Meesho
4. Reliance Digital
# PROJECT MODULES
1. Input Module – Takes product name
2. Data Module – Contains product-price data
3. Comparison Module – Compares prices, finds best deal
4. Output Module – Displays all prices, best price, and savings
# ALGORITHM
1.	Start
2.	Ask the user for a product name 
3.	Check if the product exists in the database
4.	If not, show “Product not found” and stop
5.	Fetch price values from all stores 
6.	Find the store with the lowest price 
7.	Calculate savings (difference between other prices and minimum price)
8.	Display
•	All store prices
•	Best deal store and price 
•	Saving amount
9.	End
# HOW TO RUN THE PROGRAM
1. Install Python.
2. Create a folder for your project.
3. Save your file as main.py inside the folder.
4. Open Command Prompt/Terminal.
5. Move to your project folder:
cd path/to/folder
6. Run the program:
python main.py
7. Enter the product name when the program asks.
#  FUTURE ENHANCEMENT
1. Add Real-Time Price Fetching
Connect the program with real e-commerce websites (Amazon, Flipkart, etc.) using APIs or web scraping to show live prices.
2. Add More Stores
Include more simulated or real stores to make comparison more useful.
3. User Login & History
Allow users to create an account and save their product search history.
4. Price Drop Alerts
Notify users when the price of a selected product decreases.
5. Add Categories Automatically
Program can auto-detect product category instead of manual input.
6. Create a GUI or Mobile App
Convert your Python program into a simple website or Android app for better usability.

