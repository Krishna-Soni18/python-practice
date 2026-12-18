# 🐍 Python Practice

A collection of Python programs and projects I have practiced and developed while learning Python.

## 📁 Structure

| Folder | What's inside |
|---|---|
| `algorithms/` | Binary Search, Bubble Sort, Merge Sort |
| `basic program/` | Age Calculator, ATM, Voting Checker, Contacts, Marks Calculator, Grade Calculator, Guess the Number, Food Ordering, To-Do List, Console Expense Tracker |
| `GUI Type/` | Calculator (Tkinter), Yearly Calendar (Tkinter) |
| `Patterns/` | Turtle and matplotlib art: Mandala, Rainbow, Starburst, Circles, Python Logo, Chess Board, Shivaji Maharaj particle animation, star patterns |
| `Data-Project/` | Pandas basics, Weather ETL pipeline (API + SQLite), E-commerce SQL pipeline, Library system, Student management (SQLite) |
| `utilities/` | Live clock, QR code generator, Chat (socket server/client) |

## 📸 Screenshots

| Calculator | Calendar | Shivaji Maharaj Animation |
|---|---|---|
| ![Calculator](Screenshot/calculator.png) | ![Calendar](Screenshot/calendar.png) | ![Shivaji](Screenshot/shivaji.png) |

| Weather Pipeline | Python Logo | Rainbow |
|---|---|---|
| ![Weather](Screenshot/weather.png) | ![Logo](Screenshot/python_logo.png) | ![Rainbow](Screenshot/rainbow.png) |

## ▶️ How to run

1. Install Python 3.9 or newer.
2. Install the libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run any program, for example:
   ```bash
   python algorithms/binary_search.py
   ```

> The Shivaji Maharaj animation needs its image file in the same folder.
> `chat.py`: run it twice, once as server (`s`) and once or more as client (`c`).
>
 ## 🌦️ Weather ETL Pipeline

- Extracts live weather data for 4 Indian cities using Open-Meteo API.
- Handles API errors using try-except.
- Validates missing weather data.
- Stores raw data in SQLite.
- Transforms data using SQL.
- Converts temperature from Celsius to Fahrenheit.
- Categorizes weather as Hot, Pleasant, or Cool.
- Generates a clean report for Data Analysis.

## 🛠️ Skills practiced

Python basics, functions, file handling, SQLite and SQL, REST API (`requests`), Tkinter, turtle graphics, sockets and threading, input validation, pandas.

## 🔗 Related project

[Expense Tracker (Tkinter GUI)](https://github.com/Krishna-Soni18/Expense-Tracker)

## 👤 Author

**Krishna Soni**
