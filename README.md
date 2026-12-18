# inventory-py (eval repo)

Stock of items by SKU, with CSV import and export and a low-stock report.
Tests: `python -m pytest -q`.

- `inventory/models.py`: the `Item` record
- `inventory/store.py`: the `Store` (add, get, remove, adjust, CSV)
- `inventory/report.py`: low stock and stock value
