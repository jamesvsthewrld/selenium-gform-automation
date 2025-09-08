# Google Forms Automation

This project automates the process of submitting responses to a Google Form using Selenium WebDriver in Python. It simulates multiple respondents with randomized answers and personal information.

## Features

- Automatically fills out and submits a Google Form multiple times.
- Randomizes respondent names, ages, and answers for each submission.
- Supports three gender categories: male, female, and other.
- Answers three pages of questions with randomized choices.

## Project Structure

- [`main.py`](main.py): Main script that controls the automation flow.
- [`answerpage1.py`](answerpage1.py): Contains [`answerfirstpage`](answerpage1.py) for answering the first set of questions.
- [`answerpage2.py`](answerpage2.py): Contains [`answersecondpage`](answerpage2.py) for answering the second set of questions.
- [`answerpage3.py`](answerpage3.py): Contains [`answerthirdpage`](answerpage3.py) for answering the third set of questions.
- `chromedriver.exe`: Chrome WebDriver executable required for Selenium.

## Requirements

- Python 3.12+
- Selenium (`pip install selenium`)
- Chrome browser
- ChromeDriver (`chromedriver.exe` in project root)

## Usage

1. Install dependencies:
    ```sh
    pip install selenium
    ```
2. Download the appropriate ChromeDriver for your Chrome version and place it in the project directory.
3. Run the script:
    ```sh
    python main.py
    ```

## How It Works

- The script loads a Google Form and maximizes the browser window.
- It shuffles a list of respondent names and genders.
- For each respondent, it:
    - Fills out introductory and biography pages.
    - Selects gender.
    - Answers three pages of questions using [`answerfirstpage`](answerpage1.py), [`answersecondpage`](answerpage2.py), and [`answerthirdpage`](answerpage3.py).
    - Submits the form and prepares for the next submission.

## Customization

- To change the form URL, edit the `driver.get(...)` line in [`main.py`](main.py).
- To modify the answer choices, update the XPaths in [`answerpage1.py`](answerpage1.py), [`answerpage2.py`](answerpage2.py), and [`answerpage3.py`](answerpage3.py).
- To add or remove names, edit the `male_names`, `female_names`, and `other_names` lists in [`main.py`](main.py).

## License

This project is for educational and personal use only.
