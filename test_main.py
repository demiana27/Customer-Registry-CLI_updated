import unittest
from unittest.mock import patch
from io import StringIO
import main

#to run it python -m unittest -v


class CustomerRegistryTests(unittest.TestCase):

    def setUp(self):#setUp() is a special method in Python's unittest framework that runs before each test method.
                    #Purpose:
                    #Prepare the test environment.
                    #Reset shared data before every test.
                    #Make tests independent from each other.
                    #Prevent one test from affecting another.
        main.customers.clear()
        
        
# Tests that a customer can be added successfully.

    @patch("builtins.input", side_effect=["101", "Ahmed", "01012345678", "ahmed@example.com"])
    def test_add_customer(self, mocked_input):
        main.add_customer()
        self.assertEqual(main.customers["101"], {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        })
# Tests that duplicate customer IDs are rejected.

    @patch("builtins.input", side_effect=["101", "Mona", "01112345678", "mona@example.com"])
    def test_duplicate_id_is_rejected(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.add_customer()
        self.assertIn("Customer ID already exists", output.getvalue())
        self.assertEqual(main.customers["101"]["name"], "Ahmed")
# Tests that customers with empty names cannot be added.

    @patch("builtins.input", side_effect=["102", "   "])
    def test_empty_name_is_rejected(self, mocked_input):
        main.add_customer()
        self.assertNotIn("102", main.customers)
# Tests that an empty customer list displays the correct message.

    def test_view_empty_customers(self):
        output = StringIO()
        with patch("sys.stdout", output):
            main.view_customers()
        self.assertIn("No customers registered yet", output.getvalue())
# Tests that customer details are displayed correctly.

    def test_view_customers_shows_details(self):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.view_customers()
        self.assertIn("Ahmed", output.getvalue())
        self.assertIn("01012345678", output.getvalue())
        self.assertIn("ahmed@example.com", output.getvalue())
# Tests that an existing customer can be searched successfully.

    @patch("builtins.input", return_value="101")
    def test_search_existing_customer(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()
        self.assertIn("Customer Found", output.getvalue())
        self.assertIn("Ahmed", output.getvalue())
# Tests that an existing customer can be searched successfully.

    @patch("builtins.input", return_value="999")
    def test_search_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()
        self.assertIn("Customer not found", output.getvalue())
# Tests that customer information can be updated correctly.

    @patch("builtins.input", side_effect=["101", "Mona", "", "mona@example.com"])
    def test_update_customer_fields(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        main.update_customer()
        self.assertEqual(main.customers["101"], {
            "name": "Mona", "phone": "01012345678", "email": "mona@example.com"
        })
# Tests that updating a non-existing customer is rejected.

    @patch("builtins.input", side_effect=["999"])
    def test_update_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.update_customer()
        self.assertIn("Customer not found", output.getvalue())
# Tests that an existing customer can be deleted successfully.

    @patch("builtins.input", return_value="101")
    def test_delete_existing_customer(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed", "phone": "01012345678", "email": "ahmed@example.com"
        }
        main.delete_customer()
        self.assertNotIn("101", main.customers)
# Tests that deleting a non-existing customer is rejected.

    @patch("builtins.input", return_value="999")
    def test_delete_missing_customer(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.delete_customer()
        self.assertIn("Customer not found", output.getvalue())
      # Tests that empty or whitespace-only customer IDs are rejected.
  
    @patch("builtins.input", side_effect=["   "])
    def test_empty_customer_id_is_rejected(self, mocked_input):
        output = StringIO()

        with patch("sys.stdout", output):
            main.add_customer()

        self.assertIn("Customer ID cannot be empty", output.getvalue())
        self.assertEqual(main.customers, {})
     # Tests that invalid menu choices are handled correctly.
   
    @patch("builtins.input", side_effect=["9", "6"])
    def test_invalid_menu_choice_then_exit(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.main()
        self.assertIn("Invalid choice", output.getvalue())
        self.assertIn("Goodbye", output.getvalue())
# Tests that customer IDs are trimmed and converted to uppercase.

    @patch("builtins.input", side_effect=[" abc ", "Mona", "01112345678", "mona@example.com"])
    def test_customer_id_is_normalized_when_adding(self, mocked_input):
        main.add_customer()

        self.assertIn("ABC", main.customers)
        self.assertNotIn(" abc ", main.customers)
   # Tests that duplicate IDs are rejected after normalization.
     
    @patch("builtins.input", return_value=" abc ")
    def test_duplicate_id_after_normalization_is_rejected(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        output = StringIO()
        with patch("sys.stdout", output):
            main.add_customer()

        self.assertIn("Customer ID already exists", output.getvalue())
        self.assertEqual(main.customers["ABC"]["name"], "Ahmed")
        self.assertEqual(len(main.customers), 1)
        
        
# Tests that searching works with lowercase IDs and extra spaces.
    @patch("builtins.input", return_value=" abc ")
    def test_search_customer_with_normalized_id(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()

        self.assertIn("Customer Found", output.getvalue())
        self.assertIn("Ahmed", output.getvalue())


    # Tests that updating works with lowercase IDs and extra spaces.
    @patch("builtins.input", side_effect=[" abc ", "Mona", "", ""])
    def test_update_customer_with_normalized_id(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["ABC"]["name"], "Mona")
        self.assertEqual(main.customers["ABC"]["phone"], "01012345678")
        self.assertEqual(main.customers["ABC"]["email"], "ahmed@example.com")


    # Tests that deleting works with lowercase IDs and extra spaces.
    @patch("builtins.input", return_value=" abc ")
    def test_delete_customer_with_normalized_id(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.delete_customer()

        self.assertNotIn("ABC", main.customers)
        
        
        # Tests that updating with an empty customer ID is rejected.
    @patch("builtins.input", return_value="   ")
    def test_update_empty_customer_id(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        output = StringIO()
        with patch("sys.stdout", output):
            main.update_customer()

        self.assertIn("Customer ID cannot be empty", output.getvalue())
        self.assertEqual(main.customers["ABC"]["name"], "Ahmed")
        
        # Tests that deleting with an empty customer ID is rejected.
    @patch("builtins.input", return_value="   ")
    def test_delete_empty_customer_id(self, mocked_input):
        main.customers["ABC"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        output = StringIO()
        with patch("sys.stdout", output):
            main.delete_customer()

        self.assertIn("Customer ID cannot be empty", output.getvalue())
        self.assertIn("ABC", main.customers)

    @patch("builtins.input", return_value="")
    def test_search_with_empty_id(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()
        self.assertIn("Customer ID cannot be empty", output.getvalue())
        
    @patch("builtins.input", return_value="   ")
    def test_search_with_whitespace_only_id(self, mocked_input):
        output = StringIO()
        with patch("sys.stdout", output):
            main.search_customer()

        self.assertIn("Customer ID cannot be empty", output.getvalue())
        

# Add —> Empty String
    @patch("builtins.input", return_value="")
    def test_add_customer_with_empty_id(self, mocked_input):
        output = StringIO()    
        with patch("sys.stdout", output):        
            main.add_customer()
        self.assertIn("Customer ID cannot be empty", output.getvalue())    
        self.assertEqual(main.customers, {})


# Update —> Empty String
    @patch("builtins.input", return_value="")
    def test_update_customer_with_empty_id(self, mocked_input):
        main.customers["ABC"] = {        "name": "Ahmed",        "phone": "01012345678",        "email": "ahmed@example.com"    }    
        output = StringIO()    
        with patch("sys.stdout", output):        
            main.update_customer()    
        self.assertIn("Customer ID cannot be empty", output.getvalue())    
        self.assertEqual(main.customers["ABC"]["name"], "Ahmed")



#Delete —> Empty String
    @patch("builtins.input", return_value="")
    def test_delete_customer_with_empty_id(self, mocked_input):
        main.customers["ABC"] = {        "name": "Ahmed",        "phone": "01012345678",        "email": "ahmed@example.com"    }    
        output = StringIO()    
        with patch("sys.stdout", output):
            main.delete_customer()
        self.assertIn("Customer ID cannot be empty", output.getvalue())    
        self.assertIn("ABC", main.customers)





    

if __name__ == "__main__":
    unittest.main(verbosity=2)
