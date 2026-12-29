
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

## Bug 1

- **Module / function:** catalog.py -> search()
- **What we suspected and why:** The search compares the keyword directly with the product title, so the search may be case-sensitive.
- **What we did:** We added a product titled `Python Programming` and searched for `python` using lowercase letters.
- **What we observed (the wrong result):** The test failed because the search returned an empty list instead of finding `book1`.
- **What we expected instead:** Searching for `python` should find a product titled `Python Programming`, regardless of letter case.
- **Initial status:** Not fixed yet. We first wrote and ran the regression test to demonstrate the bug.
- **The fix we made:** Changed the search comparison to lowercase both the keyword and product title, making the search case-insensitive.
- **Author of this finding:** Kay

## Bug 2

- **Module / function:** cart.py -> total()
- **What we suspected and why:** The loop in `total()` uses `range(len(self.items) - 1)`, which looked like it might skip the last item in the cart.
- **What we did:** We added two products priced at 30 and 20, added both products to a cart, and tested that the total should be 50.
- **What we observed (the wrong result):** The test failed with `assert 30 == 50`. The cart total was 30, so the second item was not included.
- **What we expected instead:** The total should include every item in the cart, so the result should be 50.
- **Initial status:** Not fixed yet. We first wrote and ran the regression test to demonstrate the bug.
- **The fix we made:** Changed `range(len(self.items) - 1)` to `range(len(self.items))` so the loop includes every item in the cart.
- **Author of this finding:** Argon

## Bug 3

- **Module / function:** cart.py -> import_products()
- **What we suspected and why:** The function increments `count` once for every imported product, but returns `count + 1`, which looked like it would report one extra product.
- **What we did:** We imported two products and tested that the function should return 2.
- **What we observed (the wrong result):** The test failed because the function returned 3 instead of 2.
- **What we expected instead:** The function should return the actual number of products imported, which is 2.
- **Initial status:** Not fixed yet. We first wrote and ran the regression test to demonstrate the bug.
- **The fix we made:** Changed `return count + 1` to `return count` so the function returns the actual number of products imported.
- **Author of this finding:** Ivan

## Bug 4

- **Module / function:** cart.py -> checkout()
- **What we suspected and why:** The function's documentation says that checkout should return None when the cart is empty, but the original implementation creates and returns an order without checking whether the cart contains items.
- **What we did:** We created an empty cart and tested whether `checkout()` returned None.
- **What we observed (the wrong result):** The original AI-generated test failed with `assert [] is None`, confirming that the original implementation returned an empty list instead of `None`. The test passed against the fixed application.
- **What we expected instead:** The function should return `None` when the cart is empty and should not save an empty order to order history.
- **Initial status:** Not fixed yet. We first wrote the regression test to check the expected behavior.
- **The fix we made:** Added a check for an empty cart that returns `None` before creating or storing an order.
- **Author of this finding:** Coe

## Bug 5

- **Module / function:** users.py -> login()
- **What we suspected and why:** The login function removes non-alphanumeric characters from the supplied password before comparing it with the stored password.
- **What we did:** We registered a user with the password `p@ssword!` and attempted to log in using the exact same password.
- **What we observed (the wrong result):** The test failed because login returned False even though the supplied password exactly matched the registered password.
- **What we expected instead:** Login should accept the exact password that was registered, including special characters.
- **Initial status:** Not fixed yet. We first wrote and ran the regression test to demonstrate the bug.
- **The fix we made:** Removed the password-cleaning step and changed the comparison to use the exact password supplied by the user.
- **Author of this finding:** Cliff


