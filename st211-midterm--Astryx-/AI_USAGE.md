# AI Usage Declaration and Audit

**Group:** Astryx
## Group Members

- Kaung Htet Wai (Argon) - 6805140029
- Bhone Myat Kyaw (Ivan) - 6805140041
- Phone Pyae Thaik (Cliff) - 6805140054
- Hmone Nathar Min Yu (Felix) - 6805140049
- Kay Thari Zaw (Kay) - 6805140044
- Chan Myae Myae Zaw (Coe) - 6805140032

**Part D3 of the midterm — 20 marks.** Part 1 is required but carries no marks;
its absence is an academic-honesty matter. Part 2 is worth 16 (2 per test).
Parts 3 and 4 together are worth 4.

Before you submit, check all eight boxes:

- [x] Part 1 declaration complete, or the "no AI used" statement written
- [X] All eight tests appear in the summary table with a verdict
- [X] All eight have **two** pasted evidence runs (shipped code, and your fixed code)
- [X] Part 3 coverage table filled in against `FINDINGS.md`
- [X] Part 4 verdict written, under 400 words
- [X] Every audit entry names the member who did it
- [X] No claim made that you cannot demonstrate from pasted output
- [X] File committed as `AI_USAGE.md` in the repository root


---

## Part 1 — AI Usage Declaration

### Tool: ChatGPT (OpenAI)

**Purpose:**

We used ChatGPT for clarification, suggestions, reviewing AI-generated tests, and discussing possible regression tests and bug fixes for the bookstore application.

**Outcome:**

We did not accept AI-generated tests or fixes directly without review. We examined suggestions, modified them where appropriate, and validated the resulting tests and fixes against the original and fixed applications.

Most of the work was performed by us, including investigating the application, writing and running tests, fixing bugs, and checking the results.

We used the test results and application behavior to evaluate whether the supplied AI-generated tests detected genuine defects, passed without detecting a defect, or asserted requirements that were not specified.


---


## Part 2 — Audit of the Supplied Test Set


### Classification Guide

| Shipped Code | Fixed Code | What This Tells You | Verdict |
|---|---|---|---|
| ❌ FAIL | ✅ PASS | The test failed when the bug existed and passed after the fix. | **Genuine detection** |
| ✅ PASS | ✅ PASS | The test passed before and after the fix. | **Detects nothing** |
| ✅ PASS | ❌ FAIL | The test expected buggy behavior and failed after the correct fix. | **Locks in the bug** |
| ❌ FAIL | ❌ FAIL | The test failed both times, testing unrelated behavior or an unsupported requirement. | **Invented requirement** |


### Summary Table

| # | Test | What it claims to catch | Shipped | Fixed | Verdict | Auditor |
|---:|---|---|---|---|---|---|
| 1 | `test_cart_total_sums_items` | Cart total includes every item | FAIL | PASS | Genuine detection | Ivan |
| 2 | `test_login_rejects_wrong_password` | Rejects an incorrect password | PASS | PASS | Detects nothing | Ivan |
| 3 | `test_search_finds_exact_title` | Finds a product by its exact title | PASS | PASS | Detects nothing | Ivan |
| 4 | `test_import_returns_count` | Product import returns the correct count | FAIL | PASS | Genuine detection | Ivan |
| 5 | `test_register_duplicate_returns_false` | Rejects duplicate registration | PASS | PASS | Detects nothing | Ivan |
| 6 | `test_checkout_empty_returns_none` | Empty-cart checkout returns `None` | FAIL | PASS | Genuine detection | Ivan |
| 7 | `test_add_to_cart_returns_true_for_known_product` | Adding a known product succeeds | PASS | PASS | Detects nothing | Ivan |
| 8 | `test_search_is_limited_to_ten_results` | Search returns at most ten results | FAIL | XFAIL | Invented requirement | Ivan |

**Summary:** 3 genuine detections, 4 tests that detect nothing, 0 tests that lock in a bug, and 1 invented requirement.

### Detailed Test Audits

#### Test 1 — `test_cart_total_sums_items`

**Audited by:** Ivan

**What it claims to catch:** Checks whether the cart total includes the prices of every item.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_cart_total_sums_items FAILED
assert c.total() == 30
E       assert 10 == 30
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_cart_total_sums_items PASSED
```

**What the pair proves:** The original total was 10 instead of 30 because the last item was skipped. The fixed version passed. This is a genuine detection.

**Verdict:** Genuine detection — FAIL then PASS.

---

#### Test 2 — `test_login_rejects_wrong_password`

**Audited by:** Ivan

**What it claims to catch:** Checks that an incorrect password is rejected.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_login_rejects_wrong_password PASSED
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_login_rejects_wrong_password PASSED
```

**What the pair proves:** The test passed against both versions. It did not exercise the actual defect involving correct passwords containing special characters.

**Verdict:** Detects nothing — PASS then PASS.

---

#### Test 3 — `test_search_finds_exact_title`

**Audited by:** Ivan

**What it claims to catch:** Checks whether catalog search finds a product using its exact title.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_search_finds_exact_title PASSED
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_search_finds_exact_title PASSED
```

**What the pair proves:** The test used matching capitalization and did not expose the case-sensitive search defect.

**Verdict:** Detects nothing — PASS then PASS.

---

#### Test 4 — `test_import_returns_count`

**Audited by:** Ivan

**What it claims to catch:** Checks whether importing products returns the correct count.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_import_returns_count FAILED
AssertionError: assert 3 == 2
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_import_returns_count PASSED
```

**What the pair proves:** The original application returned 3 for two imported products. The fixed version passed.

**Verdict:** Genuine detection — FAIL then PASS.

---

#### Test 5 — `test_register_duplicate_returns_false`

**Audited by:** Ivan

**What it claims to catch:** Checks whether registering the same username twice is rejected.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_register_duplicate_returns_false PASSED
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_register_duplicate_returns_false PASSED
```

**What the pair proves:** Duplicate registration was already handled correctly in the original application.

**Verdict:** Detects nothing — PASS then PASS.

---

#### Test 6 — `test_checkout_empty_returns_none`

**Audited by:** Ivan

**What it claims to catch:** Checks that checking out an empty cart returns `None`.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_checkout_empty_returns_none FAILED
assert Cart(Catalog()).checkout() is None
E       assert [] is None
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_checkout_empty_returns_none PASSED
```

**What the pair proves:** The original implementation returned `[]` instead of `None`. The fixed version passed.

**Verdict:** Genuine detection — FAIL then PASS.

---

#### Test 7 — `test_add_to_cart_returns_true_for_known_product`

**Audited by:** Ivan

**What it claims to catch:** Checks whether adding an existing product to the cart succeeds.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_add_to_cart_returns_true_for_known_product PASSED
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_add_to_cart_returns_true_for_known_product PASSED
```

**What the pair proves:** Adding a known product already worked in the original application.

**Verdict:** Detects nothing — PASS then PASS.

---

#### Test 8 — `test_search_is_limited_to_ten_results`

**Audited by:** Ivan

**What it claims to catch:** Assumes catalog search should return no more than ten results.

**Evidence — shipped code**
```text
ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results FAILED
AssertionError: assert 20 <= 10
```

**Evidence — fixed code**
```text
ai_review/test_ai_generated.py::test_search_is_limited_to_ten_results XFAIL
AssertionError: assert 20 <= 10
```

**What the pair proves:** Both versions returned 20 results. The supplied project requirements do not establish a ten-result limit, so this is an invented requirement rather than a demonstrated defect.

**Verdict:** Invented requirement — FAIL then XFAIL.

The test failed against the shipped code because it returned 20 results, exceeding the assumed limit of 10. Against the fixed code, pytest reported XFAIL because the test's assertion still fails, but the test is marked as an expected failure. The project requirements do not specify a ten-result limit, so this test does not demonstrate a genuine defect.


### Conclusion

The supplied test set detected three genuine defects: cart total calculation, product-import count, and empty-cart checkout. Four tests passed against both versions and detected nothing. One test assumed a ten-result search limit that was not specified in the project requirements.

## Part 3 — Coverage Against Our Own Bug Hunt

The five bugs documented in `FINDINGS.md` were compared against the supplied AI-generated test set. A test only counts as detecting a bug if its assertions exercise the defective behavior.


| Bug from `FINDINGS.md` | We found it | The supplied set catches it | Which test, and how we established that |
|---|---|---|---|
| Bug 1 — Case-insensitive catalog search | Yes | No | `test_search_finds_exact_title` passes with matching capitalization and misses the case-sensitivity defect. |
| Bug 2 — Cart total skips the last item | Yes | Yes | `test_cart_total_sums_items` fails against the original application and passes against the fixed application. |
| Bug 3 — Product import returns the wrong count | Yes | Yes | `test_import_returns_count` fails against the original application and passes against the fixed application. |
| Bug 4 — Empty-cart checkout returns the wrong value | Yes | Yes | `test_checkout_empty_returns_none` fails against the original application and passes against the fixed application. |
| Bug 5 — Login rejects passwords containing special characters | Yes | No | `test_login_rejects_wrong_password` does not test a correct password containing special characters. |


The supplied test set detects three of our five documented bugs. It misses the catalog case-sensitivity bug and the special-character password bug because its assertions do not exercise those behaviors.

---

## Part 4 — Verdict 
### 1. Which failure mode was most common?

The most common result was that a test passed against both the original and fixed applications. Four of the eight supplied tests had this result: wrong-password rejection, exact-title search, duplicate registration, and adding a known product to the cart. These tests did not demonstrate that they could detect a defect in the original application.

### 2. Why is a test that passes against buggy code more dangerous than one that crashes?

A crashing test attracts attention because something is visibly wrong. A test that passes against buggy code can create false confidence and allow a defect to remain unnoticed. For example, the supplied wrong-password test passed against both versions but did not catch the separate problem with passwords containing special characters.

### 3. Did the supplied set catch anything you had missed?

The supplied tests helped confirm defects involving cart totals, import counts, and empty-cart checkout. However, the exact-title search test did not check case-insensitive searching, and the wrong-password test did not cover special characters. These gaps show why test inputs must target the specific behavior suspected of being broken.

### 4. What will you check before trusting a generated test in future?

I will run generated tests against both the original and fixed applications, compare the observed results, inspect assertion failures, and check whether each expected behavior is actually required by the project. In this audit, the ten-result search test exposed an unsupported requirement, so I will also verify that a test's assumptions come from the specification rather than being invented.


---

## Appendix (optional)

Prompts, or notes on AI use, that support Part 1.
