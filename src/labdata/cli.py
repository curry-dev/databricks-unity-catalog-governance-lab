"""Run offline fixture checks: python -m labdata.cli"""
from pathlib import Path
from .validate import load_orders, validate_orders, apply_upserts

def main():
    root = Path(__file__).resolve().parents[2]
    start = load_orders(root / 'data/orders_initial.csv')
    delta = load_orders(root / 'data/orders_incremental.csv')
    errs = validate_orders(start) + validate_orders(delta)
    if errs:
        raise SystemExit('\n'.join(errs))
    merged = apply_upserts(start, delta)
    print(f'initial={len(start)}, new_raw={len(delta)}, after_upsert={len(merged)}')
    print('All local checks passed. Cloud labs require a Databricks workspace.')

if __name__ == '__main__':
    main()
