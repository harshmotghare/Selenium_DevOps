# Symbiosis Admission Form - Automated Testing

This repository contains an automated UI testing suite for the Symbiosis International University Admission Form. The tests are written using Python, validation is handled through the `unittest` framework, and browser automation is driven by **Selenium WebDriver**.

This project is fully integrated with **Jenkins** for Continuous Integration (CI), allowing tests to be run automatically in a headless browser environment.

---

## 🚀 Features

*   **7 Distinct Test Cases** covering page load, form validation, error handling, and successful submission.
*   **Automatic Headless Mode** detection for Jenkins CI/CD environments.
*   **webdriver-manager integration** for automatic ChromeDriver installation and management.
*   **Strict Exit Codes** (`sys.exit(1)` and `sys.exit(0)`) to ensure Jenkins correctly marks build failures or successes based on test outcomes.

---

## 🛠️ Prerequisites

Before you can run the tests locally, assure you have the following installed:

1.  **Python 3.x**
2.  **Google Chrome Browser**
3.  **Python Dependencies**:
    Open your command prompt or terminal and run:
    ```bash
    pip install selenium webdriver-manager
    ```

---

## 💻 How to Run Locally

You can run this test suite visibly on your own computer to watch the browser automate the form.

1.  Navigate to the project folder (`HarshDev`).
2.  Ensure that `index.html` and `test_symbiosis_form.py` are in the same directory.
3.  Run the following command:
    ```bash
    python test_symbiosis_form.py
    ```

*Note: For a more detailed, colorful output, you can install `pytest` and run:*
```bash
pytest test_symbiosis_form.py -v
```

---

## ⚙️ Jenkins CI Integration

This test suite is configured to run on Jenkins as an automated build step. 

### Setting up the Jenkins Job

1.  Create a **Freestyle project** in Jenkins.
2.  In the **Source Code Management** section, point Jenkins to your local folder (using *Advanced -> Custom Workspace*) or your GitHub repository URL.
3.  In the **Build Steps** section, add an **Execute Windows batch command**:
    ```cmd
    pip install selenium webdriver-manager
    python test_symbiosis_form.py
    ```
4.  Save and click **Build Now**.

### How it Works
When the script detects it is running inside the Jenkins environment (by looking for `JENKINS_HOME` or `WORKSPACE` variables), it will:
1.  Automatically launch Chrome in **--headless** mode (an invisible browser) since servers usually don't have graphical displays.
2.  Run all 7 test cases.
3.  Report `Exit Code 0` to Jenkins if everything passes (Green Build) or `Exit Code 1` if any test fails (Red Build).

---

## 🧪 Test Cases Covered

| Test Case | Description | Expected Outcome |
| :--- | :--- | :--- |
| **TC-01** | **Page Load** | All 6 required fields and buttons should be visible on load. |
| **TC-02** | **Empty Form Submission** | Submitting blanks should trigger all validation error messages. |
| **TC-03** | **Invalid Email Format** | Emails without `@`, domain, or TLD should be rejected. |
| **TC-04** | **Valid Email Accepted** | A correct email shifts the input state to success (Green). |
| **TC-05** | **Password Validation** | Weak passwords error out; matching strong passwords succeed. |
| **TC-06** | **Gender Radio Behavior** | Selecting 'Female' automatically deselects 'Male'. |
| **TC-07** | **Success Overlay & Reset** | A fully valid form submission displays the success overlay. Clicking 'Done' resets the entire form to 0%. |

---
*Created for the Selenium Testing & Jenkins Automation Assignment.*
