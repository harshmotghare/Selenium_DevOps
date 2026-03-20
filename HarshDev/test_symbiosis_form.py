"""
================================================================
  test_symbiosis_form.py  —  Selenium Test Suite
  Symbiosis International University · Admission Form

  Test Cases : 7
  Browser    : Chrome (headless)
  Framework  : Python unittest + Selenium WebDriver

  HOW TO RUN
  ──────────
  1. Install dependencies:
       pip install selenium

  2. Make sure chromedriver is installed and in your PATH.
     (Or install via:  pip install webdriver-manager)

  3. Place this file in the same folder as index.html, then run:
       python test_symbiosis_form.py

     OR run with pytest for a nicer output:
       pytest test_symbiosis_form.py -v
================================================================
"""

import os
import time
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
try:
    # webdriver_manager is optional but recommended for automatic driver management
    from webdriver_manager.chrome import ChromeDriverManager
    _WEBDRIVER_MANAGER_AVAILABLE = True
except Exception:
    _WEBDRIVER_MANAGER_AVAILABLE = False


# ── Configuration ─────────────────────────────────────────────────────
# Absolute path to the HTML file (same folder as this script)
FORM_URL = "file:///" + os.path.abspath("index.html").replace("\\", "/")


# ── Base Test Class ────────────────────────────────────────────────────
class BaseTest(unittest.TestCase):
    """Shared setup, teardown, and helper methods for all test cases."""

    @classmethod
    def setUpClass(cls):
        """Launch Chrome once for the whole test suite."""
        options = Options()
        # options.add_argument("--headless")            # remove for visual run
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1280,900")
        # Prefer webdriver-manager when available to avoid mismatched chromedriver
        if _WEBDRIVER_MANAGER_AVAILABLE:
            service = Service(ChromeDriverManager().install())
            cls.driver = webdriver.Chrome(service=service, options=options)
        else:
            cls.driver = webdriver.Chrome(options=options)
        cls.wait   = WebDriverWait(cls.driver, 5)

    @classmethod
    def tearDownClass(cls):
        """Quit the browser after all tests finish."""
        cls.driver.quit()

    def setUp(self):
        """Reload the form fresh before every test."""
        self.driver.get(FORM_URL)
        self.wait.until(EC.presence_of_element_located((By.ID, "regForm")))

    # ── Helpers ─────────────────────────────────────────────────────
    def fill(self, field_id, value):
        """Clear a field, type a value, then tab away to trigger blur validation."""
        el = self.driver.find_element(By.ID, field_id)
        time.sleep(0.2)
        el.clear()
        time.sleep(0.2)
        el.send_keys(value)
        time.sleep(0.2)
        el.send_keys(Keys.TAB)

    def choose_course(self, value):
        """Select a course from the dropdown by its option value."""
        time.sleep(0.3)
        Select(self.driver.find_element(By.ID, "course")).select_by_value(value)
        time.sleep(0.3)

    def check_gender(self, value):
        """Click a gender checkbox chip by its value attribute."""
        time.sleep(0.3)
        cb = self.driver.find_element(
            By.CSS_SELECTOR, f'input[name="gender"][value="{value}"]'
        )
        if not cb.is_selected():
            cb.click()
        time.sleep(0.3)

    def click_submit(self):
        """Click the Submit Application button."""
        time.sleep(0.5)
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(1)

    def is_error_visible(self, error_id):
        """Return True if the error <div> has the 'show' class."""
        time.sleep(0.3)
        el = self.driver.find_element(By.ID, error_id)
        return "show" in el.get_attribute("class")

    def is_success_visible(self, success_id):
        """Return True if the success <div> has the 'show' class."""
        time.sleep(0.3)
        el = self.driver.find_element(By.ID, success_id)
        return "show" in el.get_attribute("class")

    def is_overlay_visible(self):
        """Return True if the success overlay is currently shown."""
        time.sleep(0.5)
        overlay = self.driver.find_element(By.ID, "overlay")
        return "show" in overlay.get_attribute("class")

    def fill_all_valid(self):
        """Fill every field with valid data — used by submission tests."""
        self.fill("fullName", "Ananya Sharma")
        self.fill("emailId",  "ananya@symbiosis.ac.in")
        self.fill("pwd",      "Secure@123")
        self.fill("cpwd",     "Secure@123")
        self.check_gender("Female")
        self.choose_course("mba")


# ══════════════════════════════════════════════════════════════════════
#  TEST CASES
# ══════════════════════════════════════════════════════════════════════

class TC01_PageLoad(BaseTest):
    """
    TC-01 — Page Load Check
    Verify that all 6 required form fields are present and visible
    when the page first loads.
    """

    def test_all_fields_visible_on_load(self):
        self.assertTrue(
            self.driver.find_element(By.ID, "fullName").is_displayed(),
            "Full Name field should be visible"
        )
        self.assertTrue(
            self.driver.find_element(By.ID, "emailId").is_displayed(),
            "Email ID field should be visible"
        )
        self.assertTrue(
            self.driver.find_element(By.ID, "pwd").is_displayed(),
            "Password field should be visible"
        )
        self.assertTrue(
            self.driver.find_element(By.ID, "cpwd").is_displayed(),
            "Confirm Password field should be visible"
        )
        gender_checkboxes = self.driver.find_elements(
            By.CSS_SELECTOR, 'input[name="gender"]'
        )
        self.assertEqual(len(gender_checkboxes), 4, "Expected 4 gender checkbox options")
        self.assertTrue(
            self.driver.find_element(By.ID, "course").is_displayed(),
            "Course dropdown should be visible"
        )


class TC02_EmptyFormShowsAllErrors(BaseTest):
    """
    TC-02 — Empty Form Submission
    Submitting the form without filling any field should display
    validation errors on all required fields and NOT show the success overlay.
    """

    def test_empty_submit_shows_errors(self):
        self.click_submit()
        time.sleep(0.3)  # allow DOM to update

        self.assertTrue(self.is_error_visible("nameErr"),   "Name error should appear")
        self.assertTrue(self.is_error_visible("emailErr"),  "Email error should appear")
        self.assertTrue(self.is_error_visible("pwdErr"),    "Password error should appear")
        self.assertTrue(self.is_error_visible("genderErr"), "Gender error should appear")
        self.assertTrue(self.is_error_visible("courseErr"), "Course error should appear")

        self.assertFalse(
            self.is_overlay_visible(),
            "Success overlay must NOT appear on empty submission"
        )


class TC03_InvalidEmailRejected(BaseTest):
    """
    TC-03 — Invalid Email Formats
    Three malformed email addresses should each trigger the email
    validation error message.
    """

    def _assert_bad_email(self, bad_email):
        self.fill("emailId", bad_email)
        self.assertTrue(
            self.is_error_visible("emailErr"),
            f"Email '{bad_email}' should fail validation"
        )
        # Clear for the next sub-test
        self.driver.find_element(By.ID, "emailId").clear()

    def test_no_at_symbol(self):
        self._assert_bad_email("notanemail.com")

    def test_no_domain(self):
        self._assert_bad_email("user@")

    def test_no_tld(self):
        self._assert_bad_email("user@domain")


class TC04_ValidEmailAccepted(BaseTest):
    """
    TC-04 — Valid Email Accepted
    A properly formatted email should clear the error message and
    display the green success message instead.
    """

    def test_valid_email_shows_success(self):
        self.fill("emailId", "student@symbiosis.ac.in")

        self.assertFalse(
            self.is_error_visible("emailErr"),
            "Error message should NOT appear for a valid email"
        )
        self.assertTrue(
            self.is_success_visible("emailOk"),
            "Success message SHOULD appear for a valid email"
        )


class TC05_PasswordValidation(BaseTest):
    """
    TC-05 — Password & Confirm Password Validation
    • A weak password (letters only) should show an error.
    • Matching strong passwords should show the match success message.
    • Passwords that differ should show the mismatch error.
    """

    def test_weak_password_shows_error(self):
        self.fill("pwd", "alllowercase")
        self.assertTrue(
            self.is_error_visible("pwdErr"),
            "Weak password (no uppercase / number / symbol) should show error"
        )

    def test_matching_passwords_show_success(self):
        self.fill("pwd",  "Secure@123")
        self.fill("cpwd", "Secure@123")
        self.assertFalse(
            self.is_error_visible("cpwdErr"),
            "No mismatch error when passwords are identical"
        )
        self.assertTrue(
            self.is_success_visible("cpwdOk"),
            "Success badge should appear when passwords match"
        )

    def test_mismatched_passwords_show_error(self):
        self.fill("pwd",  "Secure@123")
        self.fill("cpwd", "Different@456")
        self.assertTrue(
            self.is_error_visible("cpwdErr"),
            "Mismatch error should appear when passwords differ"
        )


class TC06_GenderRadioBehaviour(BaseTest):
    """
    TC-06 — Gender Checkbox (Radio-like Behaviour)
    Selecting one gender option should automatically deselect any
    previously selected option, so only one is active at a time.
    """

    def test_only_one_gender_selected(self):
        self.check_gender("Male")
        self.check_gender("Female")   # should deselect Male automatically

        checked = self.driver.find_elements(
            By.CSS_SELECTOR, 'input[name="gender"]:checked'
        )
        self.assertEqual(
            len(checked), 1,
            "Only one gender option should be checked at a time"
        )
        self.assertEqual(
            checked[0].get_attribute("value"), "Female",
            "The last selected option (Female) should be the active one"
        )


class TC07_SuccessSubmitAndReset(BaseTest):
    """
    TC-07 — Successful Submission & Form Reset
    Filling all fields correctly and submitting should display the
    success overlay. Clicking 'Done' should close the overlay and
    reset the entire form back to its initial state.
    """

    def test_valid_form_shows_overlay(self):
        self.fill_all_valid()
        self.click_submit()
        time.sleep(0.5)

        self.assertTrue(
            self.is_overlay_visible(),
            "Success overlay should be shown after a valid submission"
        )

    def test_done_button_resets_form(self):
        self.fill_all_valid()
        self.click_submit()
        time.sleep(0.5)

        # Click the Done button inside the overlay
        self.driver.find_element(By.CSS_SELECTOR, ".btn-done").click()
        time.sleep(0.3)

        self.assertFalse(
            self.is_overlay_visible(),
            "Overlay should be hidden after clicking Done"
        )
        self.assertEqual(
            self.driver.find_element(By.ID, "fullName").get_attribute("value"), "",
            "Name field should be empty after reset"
        )
        self.assertEqual(
            self.driver.find_element(By.ID, "progLabel").text, "0%",
            "Progress bar should reset to 0% after Done"
        )


# ── Entry Point ────────────────────────────────────────────────────────
if __name__ == "__main__":
    loader = unittest.TestLoader()
    suite  = unittest.TestSuite()

    for test_class in [
        TC01_PageLoad,
        TC02_EmptyFormShowsAllErrors,
        TC03_InvalidEmailRejected,
        TC04_ValidEmailAccepted,
        TC05_PasswordValidation,
        TC06_GenderRadioBehaviour,
        TC07_SuccessSubmitAndReset,
    ]:
        suite.addTests(loader.loadTestsFromTestCase(test_class))

    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
