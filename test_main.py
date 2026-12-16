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
#A. Name Validation Tests------------------------------------------------------------------------------------------------------------------------------------
    # Tests that names containing only numbers are rejected.
    @patch("builtins.input", side_effect=["102", "12345"])
    def test_numeric_name_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that names containing both letters and numbers are rejected.
    @patch("builtins.input", side_effect=["102", "Ahmed123"])
    def test_name_with_numbers_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that names containing spaces and allowed punctuation are accepted.
    @patch("builtins.input", side_effect=["102", "Mary-Jane O'Neil", "01012345678", "mary@example.com"])
    def test_name_with_allowed_characters_is_accepted(self, mocked_input):
        main.add_customer()

        self.assertEqual(main.customers["102"]["name"], "Mary-Jane O'Neil")


#B. Phone Validation Tests----------------------------------------------------------------------------------

    # Tests that phone numbers containing letters are rejected.
    @patch("builtins.input", side_effect=["102", "Ahmed", "010abc456"])
    def test_phone_with_letters_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that phone numbers starting with a single plus sign are accepted.
    @patch("builtins.input", side_effect=["102", "Ahmed", "+201012345678", "ahmed@example.com"])
    def test_phone_with_plus_is_accepted(self, mocked_input):
        main.add_customer()

        self.assertEqual(main.customers["102"]["phone"], "+201012345678")


    # Tests that phone numbers containing more than one plus sign are rejected.
    @patch("builtins.input", side_effect=["102", "Ahmed", "+20+1012345678"])
    def test_phone_with_multiple_plus_signs_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that a phone number containing only a plus sign is rejected.
    @patch("builtins.input", side_effect=["102", "Ahmed", "+"])
    def test_phone_with_only_plus_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)
        
#C. Email Validation Tests---------------------------------------------------------------------------------- 
    # Tests that emails without a valid basic email structure are rejected.
    @patch("builtins.input", side_effect=["102", "Ahmed", "01012345678", "invalid-email"])
    def test_invalid_email_is_rejected(self, mocked_input):
        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that emails from different providers are accepted.
    @patch("builtins.input", side_effect=["102", "Ahmed", "01012345678", "ahmed@outlook.com"])
    def test_email_with_different_provider_is_accepted(self, mocked_input):
        main.add_customer()

        self.assertEqual(main.customers["102"]["email"], "ahmed@outlook.com")


    # Tests that duplicate email addresses are rejected when adding a customer.
    @patch("builtins.input", side_effect=["102", "Mona", "01112345678", "ahmed@example.com"])
    def test_duplicate_email_is_rejected(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.add_customer()

        self.assertNotIn("102", main.customers)


    # Tests that duplicate emails are rejected even when their letter cases differ.
    @patch("builtins.input", side_effect=["102", "Mona", "01112345678", "AHMED@EXAMPLE.COM"])
    def test_duplicate_email_case_insensitive(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.add_customer()

        self.assertNotIn("102", main.customers)
        
#D. Update Validation Tests--------------------------------------------------------
    # Tests that an empty email keeps the customer's existing email during update.
    @patch("builtins.input", side_effect=["101", "", "", ""])
    def test_update_with_empty_email_keeps_old_email(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"]["email"], "ahmed@example.com")


    # Tests that a customer can keep their own existing email without being rejected as a duplicate.
    @patch("builtins.input", side_effect=["101", "", "", "ahmed@example.com"])
    def test_update_with_same_email_is_allowed(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"]["email"], "ahmed@example.com")


    # Tests that updating a customer's email to another customer's email is rejected.
    @patch("builtins.input", side_effect=["101", "", "", "mona@example.com"])
    def test_update_with_duplicate_email_is_rejected(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.customers["102"] = {
            "name": "Mona",
            "phone": "01112345678",
            "email": "mona@example.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"]["email"], "ahmed@example.com")


    # Tests that invalid phone numbers are rejected during update without changing customer data.
    @patch("builtins.input", side_effect=["101", "", "abc123", ""])
    def test_update_with_invalid_phone_is_rejected(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@example.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"]["phone"], "01012345678")



    # =========================================================
    # E. Customer ID Validation Tests
    # =========================================================

    def test_normalize_customer_id(self):
        self.assertEqual(main.normalize_customer_id(" abc123 "), "ABC123")
        self.assertEqual(main.normalize_customer_id("cus-101"), "CUS-101")
        self.assertEqual(main.normalize_customer_id("cus_101"), "CUS_101")

    def test_normalize_empty_customer_id(self):
        invalid_ids = ["", "   ", "\t"]

        for customer_id in invalid_ids:
            with self.subTest(customer_id=customer_id):
                with self.assertRaises(ValueError):
                    main.normalize_customer_id(customer_id)

    def test_normalize_customer_id_with_invalid_characters(self):
        invalid_ids = ["ABC 123", "ABC@123", "ABC.123", "ABC/123", "ABC!123"]

        for customer_id in invalid_ids:
            with self.subTest(customer_id=customer_id):
                with self.assertRaises(ValueError):
                    main.normalize_customer_id(customer_id)

    # =========================================================
    # F. Additional Phone Validation Tests
    # =========================================================

    def test_phone_with_minimum_length_is_accepted(self):
        self.assertTrue(main.is_valid_phone("1234567"))

    def test_long_phone_numbers_are_accepted(self):
        valid_phones = [
            "01012345678",
            "+201012345678",
            "+12345678901234567890",
            "123456789012345678901234567890",
        ]

        for phone in valid_phones:
            with self.subTest(phone=phone):
                self.assertTrue(main.is_valid_phone(phone))

    def test_short_phone_numbers_are_rejected(self):
        invalid_phones = ["123456", "12345", "1"]

        for phone in invalid_phones:
            with self.subTest(phone=phone):
                self.assertFalse(main.is_valid_phone(phone))

    def test_phone_with_plus_in_middle_is_rejected(self):
        self.assertFalse(main.is_valid_phone("123+4567890"))

    def test_phone_with_non_ascii_digits_is_rejected(self):
        self.assertFalse(main.is_valid_phone("٠١٠١٢٣٤٥٦٧٨"))

    # =========================================================
    # G. Additional Email Validation Tests
    # =========================================================

    def test_valid_email_formats(self):
        valid_emails = [
            "ahmed@gmail.com",
            "mona@outlook.com",
            "user123@yahoo.com",
            "first.last@gmail.com",
            "ahmed+work@gmail.com",
            "user_name@hotmail.com",
        ]

        for email in valid_emails:
            with self.subTest(email=email):
                self.assertTrue(main.is_valid_email(email))

    def test_multiple_domain_dots_are_rejected(self):
        invalid_emails = [
            "ahmed@mail.google.com",
            "user@sub.domain.com",
            "ahmed@gmail..com",
            "ahmed@gmail.com.",
            "ahmed@.gmail.com",
        ]

        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(main.is_valid_email(email))

    def test_multiple_at_symbols_are_rejected(self):
        invalid_emails = [
            "ahmed@@gmail.com",
            "ahmed@gmail.com@outlook.com",
            "@gmail.com",
            "ahmedgmail.com",
        ]

        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(main.is_valid_email(email))

    def test_consecutive_dots_in_local_part_are_rejected(self):
        self.assertFalse(main.is_valid_email("ahmed..ali@gmail.com"))

    def test_local_part_starting_or_ending_with_dot_is_rejected(self):
        invalid_emails = [".ahmed@gmail.com", "ahmed.@gmail.com"]

        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(main.is_valid_email(email))

    def test_invalid_domain_names_are_rejected(self):
        invalid_emails = [
            "ahmed@gmail",
            "ahmed@gmail.c",
            "ahmed@-gmail.com",
            "ahmed@gmail-.com",
            "ahmed@123.com",
            "ahmed@.com",
        ]

        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(main.is_valid_email(email))

    def test_email_with_spaces_is_rejected(self):
        invalid_emails = [
            "ahmed ali@gmail.com",
            "ahmed@gmail .com",
            "ahmed@gmail.com ",
            " ahmed@gmail.com",
        ]

        for email in invalid_emails:
            with self.subTest(email=email):
                self.assertFalse(main.is_valid_email(email))

    def test_empty_email_is_rejected(self):
        self.assertFalse(main.is_valid_email(""))

    # =========================================================
    # H. Email Exists Tests
    # =========================================================

    def test_email_exists_is_case_insensitive(self):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        self.assertTrue(main.email_exists("AHMED@GMAIL.COM"))
        self.assertTrue(main.email_exists("Ahmed@gmail.com"))

    def test_email_does_not_exist(self):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        self.assertFalse(main.email_exists("mona@gmail.com"))

    def test_email_exists_excludes_current_customer(self):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        self.assertFalse(
            main.email_exists("AHMED@GMAIL.COM", exclude_id="101")
        )

    def test_email_exists_with_exclude_id_detects_other_customers(self):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        main.customers["102"] = {
            "name": "Mona",
            "phone": "01112345678",
            "email": "mona@gmail.com"
        }

        self.assertTrue(
            main.email_exists("mona@gmail.com", exclude_id="101")
        )

    # =========================================================
    # I. Additional Add Customer Tests
    # =========================================================

    @patch("builtins.input", side_effect=["103", "Ahmed", "01012345678", "AHMED@GMAIL.COM"])
    def test_add_customer_stores_email_in_lowercase(self, mocked_input):
        main.add_customer()

        self.assertEqual(
            main.customers["103"]["email"],
            "ahmed@gmail.com"
        )

    @patch("builtins.input", side_effect=["103", "Ahmed", "01012345678", "ahmed@mail.google.com"])
    def test_add_customer_with_multiple_domain_dots(self, mocked_input):
        main.add_customer()

        self.assertNotIn("103", main.customers)

    @patch("builtins.input", side_effect=["103", "Ahmed", "01012345678", "ahmed@gmail"])
    def test_add_customer_with_invalid_domain(self, mocked_input):
        main.add_customer()

        self.assertNotIn("103", main.customers)

    # =========================================================
    # J. Additional Update Customer Tests
    # =========================================================

    @patch("builtins.input", side_effect=["101", "Mona", "01112345678", "ahmed@mail.google.com"])
    def test_update_with_invalid_email_preserves_old_data(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"], {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        })

    @patch("builtins.input", side_effect=["101", "", "", "MONA@GMAIL.COM"])
    def test_update_with_case_insensitive_duplicate_email(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        main.customers["102"] = {
            "name": "Mona",
            "phone": "01112345678",
            "email": "mona@gmail.com"
        }

        main.update_customer()

        self.assertEqual(
            main.customers["101"]["email"],
            "ahmed@gmail.com"
        )

    @patch("builtins.input", side_effect=["101", "", "", "NEWEMAIL@OUTLOOK.COM"])
    def test_update_stores_email_in_lowercase(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        main.update_customer()

        self.assertEqual(
            main.customers["101"]["email"],
            "newemail@outlook.com"
        )

    @patch("builtins.input", side_effect=["101", "Mona", "123456", ""])
    def test_update_with_short_phone_preserves_old_data(self, mocked_input):
        main.customers["101"] = {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        }

        main.update_customer()

        self.assertEqual(main.customers["101"], {
            "name": "Ahmed",
            "phone": "01012345678",
            "email": "ahmed@gmail.com"
        })



if __name__ == "__main__":
    unittest.main(verbosity=2)
