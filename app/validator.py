"""Validation layer — the part that makes this more than an LLM wrapper.

Filled in at Step 6. Looks up the expected record by document_number in MySQL
and returns DiscrepancyFlag objects for: quantity mismatch, unit_price beyond a
small tolerance, a SKU not on the PO, totals that don't add up, and missing
required fields.
"""

# TODO (Step 6): implement validate(extracted, expected) -> list[DiscrepancyFlag].
