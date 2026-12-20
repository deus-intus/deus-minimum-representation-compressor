import unittest
from deus_minimum_representation_compressor import compress_structured_context, estimate_tokens


class TestMinimumRepresentationCompressor(unittest.TestCase):
    def test_selects_exact_record_and_reduces_tokens(self):
        records = [
            {
                "invoice_id": f"INV-2026-{1000 + i}",
                "company": f"UK Contractor {i} Ltd",
                "net_gbp": 1000.0 + i,
                "po_status": "RECONCILED" if i != 7 else "VARIATION_UNBILLED",
                "notes": "Routine operational record metadata " * 5,
            }
            for i in range(1, 21)
        ]
        res = compress_structured_context(
            records=records,
            query="Find invoice INV-2026-1007 for UK Contractor 7 Ltd",
            required_fields=["invoice_id", "company", "po_status"],
        )
        self.assertEqual(len(res["minimal_representation_payload"]), 1)
        self.assertEqual(res["minimal_representation_payload"][0]["invoice_id"], "INV-2026-1007")
        self.assertEqual(res["minimal_representation_payload"][0]["po_status"], "VARIATION_UNBILLED")
        self.assertGreater(res["token_reduction_percentage"], 85.0)
        self.assertTrue(res["receipt_id"].startswith("DI-CMP-"))

    def test_token_estimator_positive(self):
        self.assertGreaterEqual(estimate_tokens(""), 1)
        self.assertGreater(estimate_tokens('{"a": 1, "b": "hello"}'), 3)


if __name__ == "__main__":
    unittest.main()
