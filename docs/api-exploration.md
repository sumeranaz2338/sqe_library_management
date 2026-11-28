
# Lab 12 – API Exploration

## Project
LibraryHub REST API

## Base URL
http://127.0.0.1:5000

## API Exploration Results

| Method | Endpoint | Input | Expected Response |
|---|---|---|---|
| POST | /books | title, isbn, author, copies | 201 Created |
| GET | /books/{isbn} | ISBN | 200 OK |
| POST | /members/{id}/borrow | isbn | 200 OK |
| POST | /members/{id}/return | isbn | 200 OK |
| GET | /members/{id}/fines | Member ID | 200 OK |

## Negative and Boundary Scenarios

| Scenario | Expected Status | Result |
|---|---|---|
| Unknown ISBN | 404 | Passed |
| Borrow with zero copies | 400 | Passed |
| Missing book title | 400 | Passed |
| Member borrows sixth book | 400 | Passed |

## Response Schema

GET /books/{isbn} returns:

- title
- isbn
- author
- available_copies

## Automated Testing

Command:

`python -m pytest tests/api/test_api.py -v`

Result: **10 passed**

## Observations

- The API validates required book fields.
- Unknown books return HTTP 404.
- Borrowing is rejected when no copies are available.
- A member cannot borrow more than five books.
- Returning a borrowed book restores its available copy.
- The book response contains the expected four fields.

## Note

The API was tested using Flask's test client. The Selenium UI tests will be performed in Lab 13.
