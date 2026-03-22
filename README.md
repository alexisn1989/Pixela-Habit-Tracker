📊 Pixela Habit Tracker
A Python project that uses the Pixela API to create and manage
a visual habit tracking graph — similar to GitHub's contribution graph!
📋 About
This project demonstrates full CRUD operations (Create, Read, Update, Delete)
using the Pixela API. Track any daily habit like cycling miles, coding hours,
or workout minutes and visualize your progress on a beautiful pixel graph!
✨ Features

📈 Creates visual pixel habit graph
➕ Log daily activity with custom amounts
✏️ Update previously logged entries
🗑️ Delete incorrect entries
📅 Automatic date handling
🔒 Token based authentication

🖥️ Example Output
How many miles did you bike today? 5.2
{"message":"Success.","isSuccess":true}

Visit your graph at:
https://pixe.la/@alexisn1989
🌐 View Your Graph
https://pixe.la/@alexisn1989
🛠️ Built With

Python 3
Requests library
Pixela API
datetime module

🔄 CRUD Operations Covered
OperationHTTP MethodPurposeCreatePOSTLog new activityReadGETView graph dataUpdatePUTEdit existing entryDeleteDELETERemove incorrect entry
🚀 How to Run

Make sure Python is installed
Install requests:

pip install requests

Clone this repository:

git clone https://github.com/alexisn1989/pixela-habit-tracker

Run the program:

python main.py

Enter your activity amount when prompted!

📁 Project Structure
pixela-habit-tracker/
└── main.py  ← main program
📦 Requirements
requests
datetime (built into Python)
💡 What I Learned

Full CRUD operations with REST APIs
POST, GET, PUT, DELETE HTTP methods
API authentication with headers
Token based security
Dynamic URL building with f-strings
Date formatting with strftime
Real world API workflow
Habit tracking automation

👨‍💻 Author
Alexi — Aspiring Python Developer
Currently completing Angela Yu's 100 Days of Code bootcamp
📍 Virginia Beach, VA | Open to remote opportunities
🔗 LinkedIn: your-linkedin-url
🐙 GitHub: github.com/alexisn1989
