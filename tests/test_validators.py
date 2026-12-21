import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.question_validator import validate_question
from utils.sql_validator import validate_sql


def test_question_blocked():
    assert validate_question("Delete customers table")[0] is False
    assert validate_question("Show all customers from Nashville")[0] is True


def test_sql_allowed():
    ok, _, sql = validate_sql("SELECT * FROM Customers WHERE city = 'Nashville';")
    assert ok and sql.endswith("'Nashville'")


def test_sql_blocked():
    for bad in ["DELETE FROM Customers", "DROP TABLE Customers",
                "UPDATE Customers SET city='X'", "SELECT 1; DROP TABLE Customers",
                "SELECT * FROM Customers -- hi", "PRAGMA table_info(Customers)"]:
        assert validate_sql(bad)[0] is False, bad
