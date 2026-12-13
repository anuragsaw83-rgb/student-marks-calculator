# Student Marks Calculator

A beginner-friendly Python command-line project that calculates a student's total, percentage, grade, and pass/fail result for five subjects.

## Features

- Accepts a student's name.
- Takes marks for Physics, Chemistry, Mathematics, English, and Computer Science.
- Validates marks so they must be numbers from 0 to 100.
- Calculates total marks and percentage.
- Shows a grade and pass/fail result.
- Includes automated tests.

## Requirements

- Python 3.8 or newer.
- No extra packages are required.

## Run on Android with Termux

1. Open Termux.
2. Go to the folder where you extracted this project. For example:

   ```bash
   cd ~/student_marks_calculator
   ```

3. Run the program:

   ```bash
   python main.py
   ```

## Run on a computer

Open a terminal in this folder and run:

```bash
python main.py
```

If your system uses `python3`, run `python3 main.py`.

## Example run

```text
==========================================
       STUDENT MARKS CALCULATOR
==========================================
Enter student name: Riya
Enter marks for Physics (0-100): 85
Enter marks for Chemistry (0-100): 78
Enter marks for Mathematics (0-100): 92
Enter marks for English (0-100): 88
Enter marks for Computer Science (0-100): 95

==========================================
             RESULT REPORT
==========================================
Student: Riya
Physics                85.0/100
Chemistry              78.0/100
Mathematics            92.0/100
English                88.0/100
Computer Science       95.0/100
------------------------------------------
Total:       438.0/500
Percentage:  87.60%
Grade:       A
Result:      PASS
==========================================
Note: This is a sample calculator, not an official marksheet.
```

## Grade rules used

| Percentage | Grade |
|---|---|
| 90–100% | A+ |
| 80–89.99% | A |
| 70–79.99% | B |
| 60–69.99% | C |
| 50–59.99% | D |
| 33–49.99% | E |
| Below 33%, or any subject below 33 | F |

A student must score at least 33 in every subject to pass. These are example rules only. Change them in `main.py` if a school uses a different grading policy.

## Run the tests

From the project folder:

```bash
python -m unittest discover -s tests -v
```

The tests check high scores, regular passes, a failed subject, invalid marks, and empty input.

## Project files

```text
student_marks_calculator/
├── main.py
├── README.md
└── tests/
    └── test_main.py
```

## Important note

This is an educational sample, not an official school marksheet or examination result system. Use fictional names and marks in public screenshots. Do not upload real students' personal information.

## License

MIT License. You may use, modify, and share this project. If you sell a modified version, describe honestly what you changed and do not claim someone else's work as your own.
