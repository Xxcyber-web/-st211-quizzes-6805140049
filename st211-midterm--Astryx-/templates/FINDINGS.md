
# Bug-Hunt Findings Log

**Group:** Astryx

## Group Members

- Kaung Htet Wai (Argon) — 6805140029
- Bhone Myat Kyaw (Ivan) — 6805140041
- Phone Pyae Thaik (Cliff) — 6805140054
- Hmone Nathar Min Yu (Felix) — 6805140049
- Kay Thari Zaw (Kay) — 6805140044
- Chan Myae Myae Zaw (Coe) — 6805140032

---

## Bug 1 — Case-Insensitive Catalog Search

### The module

`catalog.py` contains the `search()` function, which searches for products by keyword.

### Suspected

The search compares the keyword directly with the product title. This may cause a search to fail when the keyword and title use different letter cases.

### Tried

We added a product titled `Python Programming` and searched for `python` using lowercase letters.

### Observed

The test failed because the search returned an empty list instead of finding `book1`.

### Expected

Searching for `python` should find the product titled `Python Programming`, regardless of letter case.

### The test

The regression test `test_catalog_search_is_case_insensitive` checks whether lowercase searches can find titles containing uppercase letters. It failed against the original implementation.

### Fixed

We changed the search comparison to convert both the keyword and product title to lowercase before comparing them. This makes the search case-insensitive.

**Author:** Kay



---

## Bug 2 — Cart Total Skips the Last Item

### The module

`cart.py` contains the `total()` function, which calculates the total price of items in the cart.

### Suspected

The loop uses `range(len(self.items) - 1)`. This looked suspicious because the loop might stop before processing the final item.

### Tried

We added two products priced at 30 and 20 to a cart and checked whether the total was 50.

### Observed

The test failed with `assert 30 == 50`. The returned total was 30, meaning the second item was not included.

### Expected

The cart total should include every item. For these two products, the correct total is 50.

### The test

The regression test `test_cart_total_includes_all_items` checks that the total includes all items in the cart. It exposed the defect in the original implementation.


### Fixed

We changed `range(len(self.items) - 1)` to `range(len(self.items))` so that the loop processes every item.

**Author:** Argon

---

## Bug 3 — Product Import Returns the Wrong Count

### The module

`cart.py` contains the `import_products()` function, which imports products and reports how many were imported.

### Suspected

The function increments `count` for each imported product but returns `count + 1`. This appeared to add one to the actual number of imported products.

### Tried

We imported two products and checked whether the function returned 2.

### Observed

The test failed because the function returned 3 instead of 2.

### Expected

The function should return the actual number of products imported. For two products, the result should be 2.

### The test

The regression test `test_import_products_returns_correct_count` checks the number returned after importing products. It exposed the incorrect count in the original implementation.

### Fixed

We changed `return count + 1` to `return count`, so the function returns the actual number of imported products.

**Author:** Ivan

---

## Bug 4 — Empty Cart Checkout Returns the Wrong Value

### The module

`cart.py` contains the `checkout()` function, which processes a cart and returns an order result.

### Suspected

The function's documentation says that checkout should return `None` when the cart is empty. However, the original implementation did not check whether the cart contained items before creating and returning an order.

### Tried

We created an empty cart and tested whether `checkout()` returned `None`.

### Observed

The original AI-generated test failed with `assert [] is None`. The original implementation returned an empty list instead of `None`. The test passed against the fixed application.

### Expected

Checkout should return `None` for an empty cart and should not save an empty order to the order history.

### The test

The regression test `test_checkout_empty_cart_returns_none` checks the result of checking out an empty cart. It failed against the original implementation and passed after the fix.

### Fixed

We added a check for an empty cart that returns `None` before creating or storing an order.

**Author:** Coe

---

## Bug 5 — Login Rejects Passwords Containing Special Characters

### The module

`users.py` contains the `login()` function, which checks a user's supplied password against the registered password.

### Suspected

The login function removes non-alphanumeric characters from the supplied password before comparing it with the stored password. This could cause a correct password containing special characters to be rejected.

### Tried

We registered a user with the password `p@ssword!` and attempted to log in using exactly the same password.

### Observed

The test failed because `login()` returned `False`, even though the supplied password exactly matched the registered password.

### Expected

Login should accept the exact password that was registered, including special characters.

### The test

The regression test `test_login_accepts_password_with_special_characters` checks whether a registered password containing special characters is accepted. It demonstrated the defect in the original implementation.

### Fixed

We removed the password-cleaning step and changed the comparison to use the exact password supplied by the user.

**Author:** Cliff

---

## Summary

The five entries above record the suspected defects, the experiments used to investigate them, the observed and expected results, the regression tests, and the fixes made by the team. The test-first sequence is important because it provides evidence that the original behavior was defective before the fix was applied.

