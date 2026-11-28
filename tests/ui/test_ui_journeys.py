import pytest
from selenium import webdriver
from selenium.webdriver.edge.options import Options
from selenium.webdriver.common.by import By
from pages.catalog_page import CatalogPage
from uuid import uuid4


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Edge(options=options)
    yield driver
    driver.quit()


@pytest.fixture
def page(browser):
    catalog = CatalogPage(browser)
    catalog.open()
    return catalog


def new_isbn():
    return "UI" + uuid4().hex[:8]


def test_add_book_to_catalog(page):
    isbn = new_isbn()
    page.add_book("UI Test Book", isbn, "Test Author", 3)

    assert "Book added successfully" in page.get_message()
    assert page.get_book_copies(isbn) == 3


def test_borrow_book_and_copies_decrease(page):
    isbn = new_isbn()
    page.add_book("Borrow Test", isbn, "Test Author", 2)

    assert "Book added successfully" in page.get_message()

    page.borrow_book(isbn)

    assert "Book borrowed successfully" in page.get_message()
    assert page.get_book_copies(isbn) == 1


def test_empty_title_validation(page):
    page.driver.find_element(By.ID, "isbn").send_keys("UI1003")
    page.driver.find_element(By.ID, "author").send_keys("Test Author")
    page.driver.find_element(By.ID, "copies").send_keys("2")
    page.driver.find_element(By.ID, "add-book-button").click()

    assert "Please enter valid book details" in page.get_message()


def test_borrow_last_copy_then_second_borrow_blocked(page):
    isbn = new_isbn()
    page.add_book("Last Copy Test", isbn, "Test Author", 1)

    assert "Book added successfully" in page.get_message()

    page.borrow_book(isbn)

    assert "Book borrowed successfully" in page.get_message()
    assert page.get_book_copies(isbn) == 0

    page.borrow_book(isbn)

    assert "No copies available" in page.get_message()
    assert page.get_book_copies(isbn) == 0