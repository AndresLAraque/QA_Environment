# QA API Testing Project (Pytest + Mock)

## 📌 Project Overview

This project demonstrates how to test an API client using:

-   Python
-   Pytest
-   Pytest fixtures
-   pytest-mock (Mocking external API calls)
-   Requests library

The goal is to show:

1.  Real API test structure
2.  Mocked API responses (no real HTTP calls)
3.  Proper project organization
4.  Clean and professional test practices

------------------------------------------------------------------------

## 📂 Project Structure

QA_Environment/ │ ├── src/ │ └── api_client.py │ ├── tests/ │ ├──
test_api_real.py │ └── test_api_mock.py │ ├── requirements.txt └──
README.md

------------------------------------------------------------------------

## 🧠 Why Use Mocks?

When you don't mock:

-   Tests depend on internet
-   API may fail randomly
-   Tests become slow
-   Results are unstable

When you mock:

-   No real HTTP call is made
-   Tests are fast
-   Tests are deterministic
-   You control responses (200, 400, 500, etc.)

------------------------------------------------------------------------

## 🧪 Example: Mocked Test

``` python
def test_get_post_success(mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"id": 1, "title": "Mocked Title"}

    mocker.patch("src.api_client.requests.get", return_value=mock_response)

    post = get_post(1)

    assert post["id"] == 1
    assert post["title"] == "Mocked Title"
```

------------------------------------------------------------------------

## ⚙️ Commands Used

### Create virtual environment

``` powershell
python -m venv venv
```

### Activate environment

``` powershell
venv\Scripts\activate
```

### Install dependencies

``` powershell
pip install pytest pytest-mock requests pytest-cov
```

### Run tests

``` powershell
pytest -v
```

### Run tests with coverage

``` powershell
pytest --cov=app --cov-report=term-missing
```

------------------------------------------------------------------------

## 🚀 Key Learning Points

-   Fixtures provide reusable test setup
-   Mocks replace external dependencies
-   Patch the object where it is used, not where it is defined
-   Keep real tests and mock tests separated
-   Never delete working tests --- extend them

------------------------------------------------------------------------

## 🎯 Professional Best Practice

-   Keep business logic in `src/`
-   Keep tests in `tests/`
-   Use mocking for unit tests
-   Use real API calls only for integration tests
-   Automate execution in CI/CD (Azure DevOps)

------------------------------------------------------------------------

Author: Andres Araque
