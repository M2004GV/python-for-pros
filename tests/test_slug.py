def slugify(name: str) -> str:
    return name.strip().lower().replace(" ", "-")

def test_slugify_lowercases_and_dashes_spaces():
    assert slugify("Release Tracker") == "release-tracker"


def test_slugify_strips_outer_whistespace():
    assert slugify("   Payments API    ") == "payments-api"


"""

Pytest -> feature if you have a lot of shared setup between tests like a
test database connection or an HTTP client

"""