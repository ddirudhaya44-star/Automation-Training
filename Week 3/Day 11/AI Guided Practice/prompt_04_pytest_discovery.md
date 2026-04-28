# Prompt 04 — How Pytest Discovers & Runs Tests

> **Prompt:** "Walk me through what happens when pytest runs a file called `test_sample.py`. How does it discover which functions to run? What makes a function a test?"

---

## The 30-second summary

When you run `pytest`, it:

1. **Finds the project root** (usually where `.venv` or `pytest.ini` lives).
2. **Walks every subfolder**, looking for files whose name starts with `test_` (or ends with `_test.py`).
3. **Opens each matching file** and looks for functions (or methods in classes) whose name starts with `test_`.
4. **Runs each test function**, calling it with any requested fixtures (like `page`).
5. **Reports pass / fail / error** based on whether an `assert` inside the function raised an error.

No `main()`. No registration. No decorators required. Name it right, and pytest finds it.

---

## Step-by-step: running `pytest test_sample.py`

Imagine this file:

```python
# test_sample.py

def helper_function():
    return 42

def test_addition():
    assert 1 + 1 == 2

def test_greeting():
    assert "hi".upper() == "HI"
```

Here's what happens:

### 1. Pytest loads the file

It imports `test_sample.py` just like Python would — any top-level code runs.

### 2. Pytest scans for test functions

It goes through every top-level function and checks the name.

| Function | Starts with `test_`? | Treated as a test? |
|----------|---------------------|--------------------|
| `helper_function` | ❌ No | Skipped |
| `test_addition` | ✅ Yes | Runs it |
| `test_greeting` | ✅ Yes | Runs it |

`helper_function` is not a test — it's just a regular function in the file. Pytest ignores it. You can still call it from inside a test.

### 3. Pytest calls each test function

For each test, pytest:
- Looks at its parameters (e.g., `page`, `tmp_path`, custom fixtures).
- Finds or creates the right value for each parameter.
- Calls the function with those values.

If the function has no parameters, pytest just calls it plain.

### 4. Pytest watches for failures

As the test runs:
- If an `assert` fails, Python raises `AssertionError` → pytest marks the test **failed**.
- If any other exception is raised (e.g., `KeyError`, `TimeoutError`) → pytest marks it **errored**.
- If the function returns without an exception → pytest marks it **passed**.

### 5. Pytest prints the summary

At the end you see something like:

```
collected 2 items
test_sample.py ..                       [100%]
2 passed in 0.01s
```

Each `.` is a passed test, `F` is a fail, `E` is an error, `s` is a skip.

---

## The discovery rules — full list

Pytest finds tests that match **all of these**:

| Where | Rule |
|-------|------|
| Folder | Searched recursively from where you ran `pytest`. |
| File | Starts with `test_` OR ends with `_test.py`. |
| Function | Starts with `test_`, outside of a class. |
| Method in class | Starts with `test_`, inside a class whose name starts with `Test`. |
| Class | Must start with `Test` and not have an `__init__` method. |

These rules are configurable (in `pytest.ini`), but the defaults above are what 95% of projects use.

---

## What "makes" a function a test?

Just **two things**:

1. Its **name** starts with `test_`.
2. It lives in a file pytest discovers.

That's it. No inheritance, no decorator, no registry. Python functions + naming convention = a test.

---

## Why this matters for AI-generated code

AI often produces test files that look fine but pytest silently ignores, because:

- The file is named `sample_tests.py` instead of `test_sample.py` — **not collected**.
- The function is named `verify_login` instead of `test_verify_login` — **not run**.
- The file lives outside the discovery path — **not found**.

When you paste an AI-generated test and get `collected 0 items`, **check the naming first**. It's the single most common silent failure.

---

## Two commands you'll use a lot

```powershell
pytest --collect-only   # list every test pytest would run, without running them
pytest -v               # run tests and show each name individually
```

`--collect-only` is gold for debugging "why isn't pytest seeing my test?" — it tells you exactly what it found.
