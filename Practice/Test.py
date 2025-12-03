import pytest


@pytest.fixture(scope="class")
def db_connection():
    print("opening DB connection")
    return "DB Connected"

class TestAPI:
    def test_one(self, db_connection):
        assert db_connection == "DB Connected"

    def test_two(self, db_connection):
        assert db_connection == "DB Connected"
