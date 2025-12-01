📇 Customer Management System – Python OOP Project

A beginner-friendly Customer Management System built using Python, Object-Oriented Programming (OOP), and JSON file storage.

This project helps you manage:

Customer details

Customer types (Regular, Premium)

Storing all customers in a JSON file

Loading customers back into the system

Displaying customer info

Understanding OOP concepts used in real projects

Perfect for learning Python, OOP concepts, and interview preparation.

🚀 Features
✔ Add New Customer

Stores name, email, phone number, and type.

✔ View All Customers

Displays saved customer details in a clean format.

✔ Convert Objects to Dictionary

Using to_dict() for easy JSON storage.

✔ Load Data From JSON

Automatically reads all saved customers when the program starts.

✔ Encapsulation

Uses private variables like _phone.

✔ Inheritance

RegularCustomer and PremiumCustomer inherit from Customer.

✔ Polymorphism

Each customer type can have its own method behavior.

🗂 Project Structure
customer_management/
│
├── customers.json        # Auto-created JSON data file
├── main.py               # Main application file
├── customer.py           # Customer classes
└── README.md             # Documentation

🧠 Concepts Used (Interview Important)
OOP Concept	Where Used
Class & Object	Customer, RegularCustomer, PremiumCustomer
Constructor (__init__)	Stores input values inside object
self keyword	Refers to the object calling the method
Encapsulation	_phone (private variable)
Inheritance	Subclasses extend base class
Polymorphism	get_details() works differently in child classes
Abstraction	Hides internal working using methods
File Handling	Saving & loading JSON data
with statement	Safely open/close files
🏗 How It Works (Simple Explanation)

You run the program

It loads all customers from customers.json

You add new customers (Regular/Premium)

Each customer becomes an object

Objects are converted to dictionary → saved into JSON

When re-running the program, data is restored from JSON

View all customers in a listing format.