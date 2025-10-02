
# Automated Testing of the GUVI Web Application

## Project Overview

This project automates the testing of the [GUVI EdTech platform](https://www.guvi.in) using Selenium, Pytest, and Python.
The test suite simulates user interactions such as navigation, login, signup, and logout, while validating critical UI functionalities.

The automation covers:

* Verification of page titles and URLs
* Validation of UI elements (buttons, tabs, chatbot)
* Positive and negative login/signup scenarios
* End-to-end navigation and logout flows
* Cross-browser testing (Chrome, Firefox, Edge supported)
* Test execution logs and HTML reports

---

## Technology Stack

* Programming Language: Python 3.13
* Testing Framework: Pytest
* Automation Tool: Selenium WebDriver
* Browser Drivers: WebDriver Manager (Chrome, Firefox), Local Path (Edge)
* Reporting and Logging: Pytest-HTML, Python logging module

---

## Project Structure

```
GUVI_Automation_Project/
│── conftest.py              # Pytest fixtures and browser setup
│── pytest.ini               # Pytest configurations (logging, report)
│── requirements.txt         # Project dependencies
│
├── pages/                   # Page Object Model (POM)
│   ├── base_page.py
│   ├── guvi_homepage.py
│   ├── signin_page.py
│   └── signup_page.py
│
├── tests/                   # Test cases
│   ├── test_validate_url.py
│   ├── test_validate_title.py
│   ├── test_validate_login_button.py
│   ├── test_validate_signup_button.py
│   ├── test_validate_signup_credentials.py
│   ├── test_validate_login_valid_credentials.py
│   ├── test_validate_login_invalid_credentials.py
│   ├── test_validate_homepage_tabs.py
│   ├── test_validate_dobby_assistant.py
│   └── test_validate_logout.py
│
├── utils/
│   ├── config.py            # Base URL, expected titles
│   └── logger.py            # Custom logger setup
│
└── reports/                 # Auto-generated logs and HTML reports
```

---

## Setup and Installation

1. Clone the repository
   `git clone https://github.com/vigneshganesan05/GUVI_Automation_Project.git`
   `cd GUVI_Automation_Project`

2. Create a virtual environment and install dependencies
   `python -m venv .venv`
   `.venv\Scripts\activate` (Windows)
   `pip install -r requirements.txt`

3. Install Browsers (if not already installed)

   * Chrome
   * Firefox
   * Edge

**Note on Edge:**
In some systems, WebDriver Manager may fail to fetch the Edge driver due to connectivity issues.
In this project, Edge was configured using a local driver path. If that happens, download the EdgeDriver manually from:
[Microsoft Edge WebDriver](https://developer.microsoft.com/en-us/microsoft-edge/tools/webdriver/)
and update the driver path in `conftest.py`.

---

## Running Tests

Run all tests on Chrome (default):
`pytest -s`

Run all tests with HTML report:
`pytest -s --html=reports/report.html --self-contained-html`

Run a single test case:
`pytest tests/test_validate_url.py::test_validate_url`

Run tests on Firefox or Edge:
`pytest -s --browser=firefox`
`pytest -s --browser=edge`

---

## Test Cases Implemented

1. Verify Homepage URL
2. Verify Homepage Title
3. Validate Login Button (visibility and clickability)
4. Validate Sign-Up Button (visibility and redirect)
5. Sign-Up with Valid Credentials
6. Login with Valid Credentials
7. Login with Invalid Credentials
8. Validate Navigation Tabs (Courses, Live Classes, Practice)
9. Validate Dobby Assistant (Chatbot)
10. Validate Logout Functionality

---

## Reports and Logs

* HTML Report: Generated inside `reports/report.html`
* Execution Logs: Stored in `reports/test_execution.log`

**Example Log Output:**

2025-10-02 00:34:03,300 - INFO - test_validate_dobby_assistant - Opening GUVI homepage...
2025-10-02 00:34:28,158 - INFO - test_validate_dobby_assistant - Dobby Guvi Assistant is visible on the homepage.
2025-10-02 00:34:37,118 - INFO - test_validate_homepage_tabs - Opening GUVI homepage...
2025-10-02 00:34:45,906 - INFO - test_validate_homepage_tabs - Courses tab is visible.

---

## Features and Good Practices

* Page Object Model (POM) for maintainable test code
* Exception handling for resilient execution
* Logger integration for both console and file logs
* Cross-browser support (Chrome, Firefox, Edge)
* Centralized configuration via `config.py`
* Auto-generated test reports and logs
* Clean, reusable, and readable codebase

---

## Notes

* Ensure stable internet connection while running tests.
* For unique Sign-Up tests, update the email address for each run (or use a temporary email).
* Keep all browsers updated to the latest version.

