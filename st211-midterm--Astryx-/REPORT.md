# REPORT.md

**Group:** Astryx

## Group Members

- Kaung Htet Wai (Argon) — 6805140029
- Bhone Myat Kyaw (Ivan) — 6805140041
- Phone Pyae Thaik (Cliff) — 6805140054
- Hmone Nathar Min Yu (Felix) — 6805140049
- Kay Thari Zaw (Kay) — 6805140044
- Chan Myae Myae Zaw (Coe) — 6805140032

## Part A — Test Types

### Smoke Testing

**What it is:**  
Smoke testing is a quick check to make sure the main parts of the application are working. It is not meant to test everything in detail, just to make sure there are no obvious problems.

**When it should run:**  
It should run after a new build, pull request, or deployment. In CI/CD, it is useful to run smoke tests first because they can find basic problems quickly.

**Bookstore examples:**
1. Checking that a new user can register successfully.
2. Checking that a product can be added to a shopping cart.

### Regression Testing

**What it is:**  
Regression testing checks that something that was working before still works after a change or bug fix.

**When it should run:**  
It should run after making changes to the application, especially after fixing a bug or adding new code.

**Bookstore examples:**
1. Checking that catalog search still works after changing the search code.
2. Checking that checkout still saves an order correctly after changing the checkout code.

### Slow Testing

**What it is:**  
Slow tests are tests that take longer because they work with a lot of data or perform a large number of operations.

**When it should run:**  
These tests are better suited to scheduled runs, such as a nightly CI run, instead of running them every time a small change is made.

**Bookstore examples:**
1. Importing tens of thousands of books and checking that they were all added.
2. Adding the same book to a cart thousands of times and checking the final total.

---

## Part B — Test Classification

### 1. Password-reset email delivered within one minute — Smoke

This is a quick check of an important feature. If it stops working, it is useful to know that immediately.

### 2. Previously fixed shipping-cost bug has not returned — Regression

This is a regression test because it is checking that a bug that was already fixed does not come back after another change.

### 3. Nightly job generates a sales report from ten years of orders — Slow

This would involve a large amount of data, so it would take longer to run and makes more sense as a scheduled test.

### 4. Payment page loads after every deployment — Smoke

The payment page is an important part of an e-commerce system, so checking that it loads after deployment is a good quick test.

### 5. Refund issued twice does not credit the customer twice — Regression

This checks for a specific problem that has already been reported, so it is a regression test to make sure the problem does not happen again.

### 6. Recommendation engine responds with one million catalogue titles — Slow

Testing the system with one million titles involves a very large dataset, so this would be better suited to a slow test.

---
## Part F — Team Reflection

### 1. Why is running only regression tests before every commit inefficient?

Running the full regression tests before every commit can take more time than necessary. Smoke tests are much quicker and can catch obvious problems first. The more complete regression tests can then be run when they are actually needed.

### 2. Why do smoke tests usually run first in a CI/CD pipeline?

Smoke tests run first because they are quick and check the most important basic functionality. If something simple is already broken, there is not much point in spending time running a lot of slower tests before fixing it.

### 3. What risks arise if slow tests are never run?

Problems that only happen with large amounts of data or lots of repeated operations could be missed. For example, in this project, the normal tests might not show a problem that only appears when importing tens of thousands of products.

### 4. Can one test belong to two categories? Give an example.

Yes, a test can belong to two categories at the same time. In our bookstore project, test_large_cart_total_includes_every_item is both a regression test and a slow test. It is a regression test because it checks that the cart total includes every item, preventing the previously fixed bug from returning. It is also a slow test because it performs 50,000 cart additions.
Test result: The test passed successfully. Pytest reported 1 passed in 0.05s. It verified that the total for 50,000 cart additions was 1,500,000.
CI/CD pipeline: This test should run as part of the full test suite during scheduled nightly runs because it is marked as slow. It should also be included in regression testing to check that the cart-total bug does not return.

### 5. What changes when bug finding and bug fixing are done by different people?

When different people find and fix a bug, the bug report needs to be clear enough for the other person to understand exactly what happened. It should include the steps or input used, what actually happened, what was expected to happen, and enough evidence to reproduce the problem. This makes it easier for the developer to investigate and fix the bug without having to ask the tester for every detail.

## Bonus Challenge (+10 Marks): Multiple Test Markers

### Test Code

```python
@pytest.mark.regression
@pytest.mark.slow
def test_large_cart_total_includes_every_item():
    """Author: Argon. Bonus: checks that a large cart total includes every item.
    Regression because Cart.total previously skipped the last item.
    Slow because the test performs 50,000 cart additions.
    """
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)

    for _ in range(50000):
        assert cart.add("book1") is True

    assert cart.total() == 1500000
```

### Explanation

- **Regression marker:** This test checks that the cart total includes every item, helping prevent the previously identified defect from returning.
- **Slow marker:** This test performs 50,000 cart additions, exercising a larger workload than basic smoke tests.
- **CI/CD pipeline:** The test can be included in regression testing and the scheduled slow or nightly suite. This allows the team to check for recurring defects while keeping quick smoke tests fast.

Pytest markers describe different characteristics of a test rather than mutually exclusive categories. Therefore, a single test can have both `regression` and `slow` markers and be selected by either test suite.