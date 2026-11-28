from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CatalogPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("http://127.0.0.1:5000/")

    def add_book(self, title, isbn, author, copies):
        self.driver.find_element(By.ID, "title").send_keys(title)
        self.driver.find_element(By.ID, "isbn").send_keys(isbn)
        self.driver.find_element(By.ID, "author").send_keys(author)
        self.driver.find_element(By.ID, "copies").send_keys(str(copies))
        self.driver.find_element(By.ID, "add-book-button").click()

    def borrow_book(self, isbn):
        button = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, f'button[data-isbn="{isbn}"]')
            )
        )

        old_message = self.get_message()
        button.click()

        self.wait.until(
            lambda d: self.get_message() != old_message
        )

    def get_message(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.ID, "message"))
        ).text

    def get_book_copies(self, isbn):
        row = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f'//tr[td[2][text()="{isbn}"]]')
            )
        )
        return int(row.find_elements(By.TAG_NAME, "td")[3].text)
 