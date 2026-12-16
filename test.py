
import unittest
import copy

from io import StringIO
import main

class TestUpdateSafety(unittest.TestCase):

    def test_rejected_update_does_not_change_registry(self):

        # Arrange: Prepare two customers
        customers = {
            "A001": {
                "name": "Ahmed",
                "email": "ahmed@gmail.com",
                "phone": "01011111111"
            },
            "A002": {
                "name": "Mona",
                "email": "mona@gmail.com",
                "phone": "01022222222"
            }
        }

        # Save the original registry
        original_customers = copy.deepcopy(customers)

        # Act + Assert: Expect the update to fail
        with self.assertRaisesRegex(
            ValueError, "Email already exists"
        ):
            update_customer(
                customers,
                "A001",
                name="Ali",
                email="MONA@GMAIL.COM",
                phone="01099999999"
            )

        # Assert: No customer data should change
        self.assertEqual(customers, original_customers)


if __name__ == "__main__":
    unittest.main()
