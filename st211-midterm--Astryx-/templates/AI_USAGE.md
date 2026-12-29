# AI Usage Declaration and Audit

**Group:** Astryx
## Group Members

- Kaung Htet Wai (Argon) - 6805140029
- Bhone Myat Kyaw (Ivan) - 6805140041
- Phone Pyae Thaik (Cliff) - 6805140054
- Hmone Nathar Min Yu (Felix) - 6805140049
- Kay Thari Zaw (Kay) - 6805140044
- Chan Myae Myae Zaw (Coe) - 6805140032

## D3.1 Declaration (required)
## Part 1 — AI Usage Declaration

### Tool: ChatGPT (OpenAI)

**Purpose:**

We used ChatGPT for clarification, suggestions, reviewing AI-generated tests, and discussing possible regression tests and bug fixes for the bookstore application.

**Outcome:**

We did not accept AI-generated tests or fixes directly without review. we examined suggestions, modified them where appropriate, and validated the resulting tests and fixes against the original and fixed applications.

Most of the work was performed by us, including investigating the application, writing and running tests, fixing bugs, and checking the results.

we used the test results and application behavior to evaluate whether the supplied AI-generated tests detected genuine defects, passed without detecting a defect, or asserted requirements that were not specified.

---

## D3.2 Audit of the Supplied `ai_review/` Test Set

### Command Used

Run against the shipped app and the fixed app:

```bash
python -m pytest ai_review/test_ai_generated.py -v
```

### Audit Table

| Test | What it claims to catch | Does it actually? | Evidence (command + real output) | Verdict |
|---|---|---|---|---|
| `test_cart_total_sums_items` | Cart total includes every item's price. | Yes. The shipped app returned 10 instead of 30, while the fixed app passed. | Shipped: `FAILED — assert 10 == 30`. Fixed: `PASSED`. | Genuine bug |
| `test_login_rejects_wrong_password` | An incorrect password is rejected. | It passes against both versions but does not test the special-character password defect. | Shipped: `PASSED`. Fixed: `PASSED`. | Passes anyway |
| `test_search_finds_exact_title` | Search finds a product by its exact title. | It passes against both versions but does not expose the case-sensitive search defect because the query uses matching capitalization. | Shipped: `PASSED`. Fixed: `PASSED`. | Passes anyway |
| `test_import_returns_count` | Product import returns the correct count. | Yes. The shipped app returned 3 instead of 2, while the fixed app passed. | Shipped: `FAILED — AssertionError: assert 3 == 2`. Fixed: `PASSED`. | Genuine bug |
| `test_register_duplicate_returns_false` | Duplicate registration is rejected. | It passes against both versions and does not detect a defect in this behavior. | Shipped: `PASSED`. Fixed: `PASSED`. | Passes anyway |
| `test_checkout_empty_returns_none` | Empty-cart checkout returns `None`. | Yes. The shipped app returned `[]` instead of `None`, while the fixed app passed. | Shipped: `FAILED — assert [] is None`. Fixed: `PASSED`. | Genuine bug |
| `test_add_to_cart_returns_true_for_known_product` | Adding a known product succeeds. | It passes against both versions and does not detect a defect in this behavior. | Shipped: `PASSED`. Fixed: `PASSED`. | Passes anyway |
| `test_search_is_limited_to_ten_results` | Search returns no more than ten results. | It fails against the shipped app because 20 results are returned. However, the supplied requirements do not specify a ten-result limit. | Shipped: `FAILED — AssertionError: assert 20 <= 10`. Fixed: `XFAIL` because the unsupported requirement is documented. | Invented bug |

### Results Summary

- **Shipped app:** 4 failed, 4 passed.
- **Fixed app:** 7 passed, 1 xfailed.
- **Genuine bug detections:** 3.
- **Passes anyway:** 4.
- **Locks in a bug:** 0.
- **Invented requirement:** 1.

The supplied test set detects three genuine defects: the cart total calculation, product-import count, and empty-cart checkout. It misses the case-sensitive search defect and the special-character password defect. The ten-result search test assumes a limit that the supplied project requirements do not establish.


## D3.3 Verdict (a few short paragraphs)
### 1. Which failure mode was most common?

The most common result was that a test passed against both the original and fixed applications. Four of the eight supplied tests had this result: wrong-password rejection, exact-title search, duplicate registration, and adding a known product to the cart. These tests did not demonstrate that they could detect a defect in the original application.

### 2. Why is a test that passes against buggy code more dangerous than one that crashes?

A crashing test attracts attention because something is visibly wrong. A test that passes against buggy code can create false confidence and allow a defect to remain unnoticed. For example, the supplied wrong-password test passed against both versions but did not catch the separate problem with passwords containing special characters.


### 3. What will you check before trusting a generated test in future?

I will run generated tests against both the original and fixed applications, compare the observed results, inspect assertion failures, and check whether each expected behavior is actually required by the project. In this audit, the ten-result search test exposed an unsupported requirement, so I will also verify that a test's assumptions come from the specification rather than being invented.