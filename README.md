# 🎬 Cinema Analyzer Project

## 🧠 Overview
A full Python project that analyzes data from a simulated cinema hall.  
It creates a seating matrix filled with random viewers (names and ages)  
and performs several types of analysis — counting, searching, grouping, and comparison.

This project is based on the example assignment **“בוחן לדוגמה תשפ״ו – Cinema Analyzer”**  
for second-year students.

---

## 📂 Project Structure
```

cinema_analyzer_project/
│
├── README.md                # Project documentation and usage guide
├── cinema_analyzer.py       # Full working program
├── algorithm_plan.docx      # Algorithm plan (step-by-step logic)
├── .gitignore               # Files excluded from Git
└── data/
├── cinema_hall_1.json   # Optional saved hall data
└── cinema_hall_2.json   # Optional second hall for comparison

````

---

## 🚀 Features

### 1️⃣ Cinema Hall Creation  
- Creates a 2D hall with user-defined rows and columns.  
- Each seat is randomly filled with a viewer or left empty.  
- Each viewer has:
  - a random **name** (from 10 options),
  - a random **age** between 8 and 80.

---

### 2️⃣ Analysis per Hall  
- Counts **children under 18** per row.  
- Finds the **row with the highest average age**.  
- Allows searching for a **specific viewer by name**.  
- Divides all viewers into **four age groups**:
  - Kids (≤12)  
  - Teens (13–17)  
  - Adults (18–64)  
  - Seniors (65+)  
- Displays results in descending order by group size.

---

### 3️⃣ Comparison Between Two Halls  
- Loads a second hall (from file or generated automatically).  
- Prints:
  - names that exist **only in Hall 1**,  
  - names that exist **only in Hall 2**,  
  - viewers appearing in **both halls with the same age**.

---

## ⚙️ How to Run
1. Open the folder in **PyCharm** or **VS Code**.  
2. Run the program:
   ```bash
   python cinema_analyzer.py
````

3. Follow the interactive steps in the console:

   ```
   Enter number of rows for Hall 1 (default 5):
   Enter number of columns for Hall 1 (default 4):
   Enter a name to search (e.g., Noa):
   Compare with a second hall? (yes/no):
   ```

---

## 🧩 Technologies Used

* **Python 3.10+**
* Built-in libraries:

  * `random`
  * `sys`

---

## 📜 Algorithm Summary

1. Ask the user for hall dimensions.
2. Randomly generate seats and viewers.
3. Analyze one hall:

   * Count minors,
   * Find average age,
   * Search by name,
   * Group by age category.
4. Optionally compare two halls:

   * Unique and shared viewers.
5. Display formatted results in English.

---

## 👤 Author

**Andrey Elgin**
