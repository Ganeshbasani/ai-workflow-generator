import unittest

from workflow import generate_workflow


class WorkflowTests(unittest.TestCase):
    def test_empty_and_non_string_input(self):
        for invalid in ("", "   ", None, 42):
            with self.subTest(invalid=invalid):
                self.assertEqual(generate_workflow(invalid), ["Please enter a valid workflow description"])

    def test_business_payment_failure(self):
        result = generate_workflow("Customer payment failed.")
        self.assertIn("Step 1: Handle failed payment", result)

    def test_deduplicates_and_numbers_steps(self):
        result = generate_workflow("Start process. Start process. Send email.")
        self.assertEqual(result, [
            "Step 1: Initiate workflow process",
            "Step 2: Send communication/notification",
        ])

    def test_unmatched_description_fallback(self):
        self.assertEqual(generate_workflow("Review inventory"), ["Step 1: Review inventory"])


if __name__ == "__main__":
    unittest.main()
