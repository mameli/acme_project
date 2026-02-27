import unittest
from acme_project.example import hello


class Testacme_project(unittest.TestCase):
    def test_hello(self):
        assert hello("Giulio") == "Hello Giulio!"


if __name__ == "__main__":
    unittest.main()
