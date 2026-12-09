# Assignment 3: Automation Testing Using Selenium

T.Y.B.Sc. (CS), 2026-27 — Lab: Software Testing  
Dept. of Computer Science, S. P. College, Pune

Simple and easy Python Selenium WebDriver solutions for **Set A** and **Set B**, tested against clean local HTML pages.

## Project Structure

- `pages/` — Local HTML demo pages for each test case:
  - `pages/college.html` — College Information System
  - `pages/banking.html` — Online Banking Application
  - `pages/feedback.html` — Online Feedback Portal
  - `pages/library.html` — Library Management System
- `set_a/` — Set A Selenium scripts:
  - `set_a/test_college_system.py` — Validates availability of `About`, `Courses`, `Admission`, and `Contact` buttons.
  - `set_a/test_online_banking.py` — Automates login (`student` / `bank123`) and secure logout.
- `set_b/` — Set B Selenium scripts:
  - `set_b/test_feedback_faq.py` — Navigates to `View FAQ` and verifies FAQ content.
  - `set_b/test_feedback_form.py` — Fills and submits the feedback form and confirms the `Thank You!` message.
  - `set_b/test_library_borrow.py` — Validates borrowing a book in the Library Management System.
- `run_all_tests.py` — Runs all 5 test scripts and prints a summary.

## Setup & Run

1. Install Selenium:
   ```bash
   pip install -r requirements.txt
   ```
2. Run any test individually:
   ```bash
   python set_a/test_college_system.py
   python set_a/test_online_banking.py
   python set_b/test_feedback_faq.py
   python set_b/test_feedback_form.py
   python set_b/test_library_borrow.py
   ```
3. Or run all tests together:
   ```bash
   python run_all_tests.py
   ```
