# AI Test Case Generator

A Django-based rule-driven software test case generator that creates test cases from software requirements.

## Features
- Enter software requirements.
- Generate positive, negative, and boundary test cases.
- Save requirements and test cases in SQLite database.
- View generated test cases.
- Export test cases as CSV.
- Manage records through Django Admin.

## Technologies Used
- Python
- Django
- HTML
- CSS
- SQLite
- Git and GitHub

## Installation

1. Clone the repository:

   `git clone https://github.com/subhashjiddu3-jpg/AI-Test-Case-Generator.git`

2. Open the project folder:

   `cd AI-Test-Case-Generator`

3. Create a virtual environment:

   `python -m venv venv`

4. Activate it on Windows PowerShell:

   `venv\Scripts\Activate.ps1`

5. Install Django:

   `pip install django python-dotenv`

6. Apply migrations:

   `python manage.py migrate`

7. Start the development server:

   `python manage.py runserver`

8. Open `http://127.0.0.1:8000/` in your browser.

## Project Type
This version uses Python rule-based logic to generate test cases locally. It does not require a paid AI API.

## Author
Subhash

## GitHub Repository
https://github.com/subhashjiddu3-jpg/AI-Test-Case-Generator