"""Seed script for NegoAgent dummy suppliers and initial product catalog."""

SUPPLIERS = [
    {
        "id": "kopikilat",
        "name": "KopiKilat",
        "min_price_per_kg": 86000,
        "initial_price_per_kg": 92000,
        "shipping_cost": 150000,
        "eta_days": 1,
        "reliability_score": 0.95,
    },
    {
        "id": "tanigrosir",
        "name": "TaniGrosir",
        "min_price_per_kg": 79000,
        "initial_price_per_kg": 95000,
        "shipping_cost": 250000,
        "eta_days": 3,
        "reliability_score": 0.88,
    },
    {
        "id": "mitraroast",
        "name": "MitraRoast",
        "min_price_per_kg": 82000,
        "initial_price_per_kg": 89000,
        "shipping_cost": 0,
        "eta_days": 2,
        "reliability_score": 0.91,
    },
]

if __name__ == "__main__":
    print(f"Prepared {len(SUPPLIERS)} supplier profiles for NegoAgent:")
    for s in SUPPLIERS:
        print(f"- {s['name']}: min Rp{s['min_price_per_kg']:,}/kg, ongkir Rp{s['shipping_cost']:,}, ETA {s['eta_days']} hari")
