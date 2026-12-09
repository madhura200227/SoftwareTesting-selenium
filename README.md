# Assignment 3: Automation Testing Using Selenium

T.Y.B.Sc. (CS), 2026-27 — Lab: Software Testing  
Dept. of Computer Science, S. P. College, Pune

Simple and easy Python Selenium WebDriver solutions for **Set A** and **Set B**.

## Project Structure

- `set_a/` — Set A Selenium scripts:
  - `set_a/test_college_system.py` — Checks `About`, `Courses`, `Admission`, and `Contact` buttons on `pages/college.html`.
  - `set_a/test_online_banking.py` — Automates login and logout on `practicetestautomation.com`.
- `set_b/` — Set B Selenium scripts:
  - `set_b/test_feedback_faq.py` — Opens `FAQ` on `sphere-community.vercel.app` and verifies FAQ text.
  - `set_b/test_feedback_form.py` — Fills and submits the form on `demoqa.com` and checks confirmation message.
  - `set_b/test_library_borrow.py` — Borrows a book on `pages/library.html` and checks borrowed status.
- `pages/` — Simple local HTML pages (`college.html`, `banking.html`, `feedback.html`, `library.html`).
- `run_all_tests.py` — Runs all 5 scripts and prints a summary.

## Setup & Run

1. Install Selenium (Chrome must be installed):
   ```bash
   pip install -r requirements.txt
   ```
2. Run any script from the project root:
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
