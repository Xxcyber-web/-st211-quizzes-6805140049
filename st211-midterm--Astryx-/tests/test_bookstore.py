"""Your test suite. Write smoke, regression, and slow tests here.

Every test MUST carry exactly one marker (@pytest.mark.smoke / regression /
slow) and name its author in the docstring, e.g.:

    @pytest.mark.smoke
    def test_login_works():
        '''Author: <name>. Smoke test for login.'''

Run:  pytest            (all)     pytest -m smoke     pytest -m regression
"""
import pytest
from bookstore_app import Users, Catalog, Cart


@pytest.mark.smoke
def test_example_register():
    """Author: <example>. Smoke: a new user can register."""
    assert Users().register("newuser", "password123") is True


# ============================================================
# SMOKE TESTS
# ============================================================
@pytest.mark.smoke
def test_catalog_search_missing_product_returns_no_results():
    """Author: Felix. Smoke: search missing product returns_no results"""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    assert catalog.search("Java") == []  # Searching for a missing product returns no results

@pytest.mark.smoke
def test_add_product_to_cart():
    """Author: Argon. Smoke: a valid product can be added to the cart."""
    catalog = Catalog()
    catalog.add_product("book1", "Python programming", 30)

    cart = Cart(catalog) 


    assert cart.add("book1") is True
    assert cart.items == ["book1"]

@pytest.mark.smoke
def test_register_user_success():
    """Author: Ivan. Smoke: a user can register successfully."""
    users = Users()

    assert users.register("ivan", "password123") is True


@pytest.mark.smoke
def test_register_duplicate_user_fails():
    """Author: Ivan. Smoke: registering an existing username fails."""
    users = Users()

    assert users.register("ivan", "password123") is True
    assert users.register("ivan", "differentpassword") is False

@pytest.mark.smoke
def test_login_success():
    """Author: Cliff. Smoke: a registered user can log in."""
    users = Users()
    users.register("alice", "password123")

    assert users.login("alice", "password123") is True


@pytest.mark.smoke
def test_login_wrong_password_rejected():
    """Author: Cliff. Smoke: login rejects an incorrect password."""
    users = Users()
    users.register("alice", "password123")

    assert users.login("alice", "wrongpassword") is False

@pytest.mark.smoke
def test_catalog_add_and_search():
    """Author: Kay. Smoke: an added product is saved and can be found."""
    catalog = Catalog()

    catalog.add_product("book1", "Python Programming", 30)

    assert "book1" in catalog.products
    assert catalog.products["book1"]["title"] == "Python Programming"
    assert "book1" in catalog.search("Python")

@pytest.mark.smoke
def test_checkout_non_empty_cart():
    """Author: Coe. Smoke: a non-empty cart can be checked out."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)
    cart.add("book1")

    assert cart.checkout() == ["book1"]
    assert cart.items == []

    

# ============================================================
# REGRESSION TESTS (the bug hunt)
# ============================================================


@pytest.mark.regression
def test_catalog_search_empty_keyword_returns_no_results():
    """Author: Felix. Regression: searching with an empty keyword returns no results."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)
    catalog.add_product("book2", "Git Basics", 20)

    assert catalog.search("") == [] 

@pytest.mark.regression
def test_import_products_returns_correct_count():
    """Author: Ivan. Regression: importing products returns the correct count."""
    catalog = Catalog()
    cart = Cart(catalog)

    products = [
        ("book1", "Python Programming", 30),
        ("book2", "Git Basics", 20),
    ]

    assert cart.import_products(products) == 2

@pytest.mark.regression
def test_cart_total_includes_all_items():
    """Author: Argon. Regression: Cart.total includes the last item."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)
    catalog.add_product("book2", "Git basics", 20)

    cart = Cart(catalog)  
    cart.add("book1")
    cart.add("book2")

    assert cart.total() == 50


@pytest.mark.regression
def test_checkout_empty_cart_returns_none():
    """Author: Coe. Regression: checkout on an empty cart returns None."""
    catalog = Catalog()
    cart = Cart(catalog)

    assert cart.checkout() is None

@pytest.mark.regression
def test_login_accepts_password_with_special_characters():
    """Author: Cliff. Regression: login accepts the exact registered password."""
    users = Users()
    users.register("alice", "p@ssword!")

    assert users.login("alice", "p@ssword!") is True

@pytest.mark.regression
def test_catalog_search_is_case_insensitive():
    """Author: Kay. Regression: catalog search ignores letter case."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    assert "book1" in catalog.search("python")

@pytest.mark.regression
def test_checkout_saves_order_to_history():
    """Author: Ivan. Regression: checkout saves the order in history."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)
    cart.add("book1")

    order = cart.checkout()

    assert order == ["book1"]
    assert cart.history() == [["book1"]]

@pytest.mark.regression
def test_remove_product_from_cart():
    """Author: Coe. Regression: removing a cart item succeeds."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)
    cart.add("book1")

    assert cart.remove("book1") is True
    assert cart.items == []

@pytest.mark.regression
def test_checkout_order_is_independent_of_cart():
    """Author: Kay. Regression: later cart changes do not change saved orders."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)
    cart.add("book1")

    order = cart.checkout()
    cart.add("book1")

    assert order == ["book1"]
    assert cart.history() == [["book1"]]

@pytest.mark.regression
def test_login_rejects_wrong_password():
    """Author: Cliff. Regression: login rejects an incorrect password."""
    users = Users()
    users.register("alice", "password123")

    assert users.login("alice", "password124") is False


# ============================================================
# SLOW TESTS
# ============================================================
# Slow because this test performs 50,000 cart additions and calculates a large total.
@pytest.mark.slow
def test_many_cart_operations():
    """Author: Coe. Slow: performs 50,000 cart additions."""
    catalog = Catalog()
    catalog.add_product("book1", "Python Programming", 30)

    cart = Cart(catalog)

    for _ in range(50000):
        assert cart.add("book1") is True

    assert len(cart.items) == 50000
    assert cart.total() == 1500000

# Slow because this test imports and stores 20,000 products.
@pytest.mark.slow
def test_import_many_products():
    """Author: Ivan. Slow: imports and stores 20,000 products."""
    catalog = Catalog()
    cart = Cart(catalog)

    products = [
        (f"book{i}", f"Book {i}", i)
        for i in range(20000)
    ]

    assert cart.import_products(products) == 20000
    assert len(catalog.products) == 20000


# ============================================================
# Bonus Test : REGRESSION + SLOW
# ============================================================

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