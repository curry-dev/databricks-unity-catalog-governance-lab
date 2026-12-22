from pathlib import Path
from labdata.validate import load_orders, validate_orders, deduplicate_for_merge, apply_upserts
ROOT = Path(__file__).resolve().parents[1]

def test_fixtures_have_valid_fields():
    for filename in ('orders_initial.csv','orders_incremental.csv'):
        assert validate_orders(load_orders(ROOT/'data'/filename)) == []

def test_incremental_has_duplicate_business_key():
    incoming = load_orders(ROOT/'data/orders_incremental.csv')
    assert len(incoming) == 3
    assert len(deduplicate_for_merge(incoming)) == 2

def test_upsert_is_idempotent():
    initial = load_orders(ROOT/'data/orders_initial.csv')
    incremental = load_orders(ROOT/'data/orders_incremental.csv')
    once = apply_upserts(initial, incremental)
    twice = apply_upserts(once, incremental)
    assert once == twice
    assert len(once) == 5
    assert next(x for x in once if x['order_id']=='O-1002')['status'] == 'SHIPPED'
