# Lab 13 – Selenium Testing Notes

## Test Environment
- Browser: Microsoft Edge
- Automation: Selenium WebDriver
- Test framework: Pytest
- Application URL: http://127.0.0.1:5000/
- Browser mode: Headless
- Synchronization: WebDriverWait
- API borrow endpoint includes a 1-second delay.

## Page Object Model
The UI automation uses `pages/catalog_page.py` as the Page Object Model. It contains methods for opening the catalog, adding books, borrowing books, checking messages, and checking available copies.

## Test Journeys
1. Add a new book to the catalog.
2. Borrow a book and verify that available copies decrease.
3. Submit an empty title and verify validation.
4. Borrow the last available copy and verify that another borrow attempt is blocked.

## Five Repeated Test Runs

| Run | Result | Execution Time |
|---|---|---:|
| 1 | 4 passed | 27.90 seconds |
| 2 | 4 passed | 26.73 seconds |
| 3 | 4 passed | 26.63 seconds |
| 4 | 4 passed | 30.20 seconds |
| 5 | 4 passed | 28.31 seconds |

Total: 20 successful test executions out of 20.

Average execution time: 27.95 seconds.

## WebDriverWait vs time.sleep

The application includes a 1-second delay in the borrow endpoint to simulate response time.

**WebDriverWait:** Waits until a specified condition is satisfied, such as the status message changing after a borrow request. It avoids unnecessary waiting and is more reliable when response times vary.

**time.sleep:** Pauses execution for a fixed duration regardless of whether the operation has completed. It may waste time or fail if the application takes longer than expected.

The implemented Selenium tests use WebDriverWait for synchronization.

## Conclusion

All four Selenium UI test journeys passed in each of the five repeated runs. The tests demonstrated consistent results, and the Page Object Model helped organize the automation code.