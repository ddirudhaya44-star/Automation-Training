# Prompt 03 — Rename Weak Test Names

> **Prompt:** "Give me five tests named in the weak way (`test_login`, `test_form`, etc.) and rename each one into a sentence that describes the expected result."

---

## The renaming formula

> **`test_<subject>_<condition>_<expected_result>`**

A strong name reads like a full English sentence. If you can't fit that shape, you probably have two tests hiding inside one.

---

## The five renames

### 1. `test_login`

| | |
|---|---|
| **Weak** | `test_login` |
| **Strong** | `test_valid_credentials_redirect_to_secure_area` |
| **Why** | "login" is the feature, not the outcome. The strong name says what kind of login (valid), and what should happen (redirect to secure area). |

### 2. `test_form`

| | |
|---|---|
| **Weak** | `test_form` |
| **Strong** | `test_contact_form_submit_shows_thank_you_message` |
| **Why** | Which form? Doing what? Expecting what? The strong version names all three: contact form, submit action, thank-you confirmation. |

### 3. `test_search`

| | |
|---|---|
| **Weak** | `test_search` |
| **Strong** | `test_search_with_empty_query_displays_validation_error` |
| **Why** | "Search" hides whether it's a happy path or edge case. Empty query is a **specific** scenario with a **specific** expected outcome. |

### 4. `test_button`

| | |
|---|---|
| **Weak** | `test_button` |
| **Strong** | `test_add_to_cart_button_increments_cart_counter` |
| **Why** | Which button? What should clicking it do? Strong name names the button and the observable side-effect. |

### 5. `test_user`

| | |
|---|---|
| **Weak** | `test_user` |
| **Strong** | `test_new_user_signup_sends_verification_email` |
| **Why** | "User" is a noun, not an action. The strong name captures the trigger (signup) and the system response (verification email sent). |

---

## Weak → Strong — patterns to recognize

| Weak smell | Fix |
|------------|-----|
| Named after a **feature** (`test_login`, `test_form`) | Name it after an **expected outcome** |
| Named after an **element** (`test_button`, `test_input`) | Name it after **what the element does** |
| "Works" in the name (`test_login_works`) | Every test is supposed to work — say what "works" means |
| One-word names (`test_search`) | Add condition + result |
| Past tense (`test_logged_in`) | Present tense reads as intention: `test_user_logs_in...` |

---

## The 3 AM test

Imagine you wake up at 3 AM to a CI alert. Which name lets you go back to sleep faster?

```
❌ test_login failed
❌ test_valid_credentials_redirect_to_secure_area failed
```

The second one tells you **exactly** what broke before you open a browser. That's the job of a good name.

---

## Self-check

Before accepting an AI-generated test name, ask:

- ☐ Could I read this aloud as a sentence?
- ☐ Does it say **what should happen**, not just **what is being tested**?
- ☐ If the test fails, does the name alone point to the feature?
- ☐ Does it imply a single, specific scenario (not two things at once)?

If the answer to any of those is "no" — rename it.
