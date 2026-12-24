from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="NegoAgent API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", "service": "negoagent-backend"}


@app.get("/a2a/suppliers")
def list_suppliers():
    """Returns the 3 mock A2A supplier profiles for initial frontend integration."""
    return [
        {
            "id": "kopikilat",
            "name": "KopiKilat",
            "card_url": "/a2a/supplier-kopikilat/agent.json",
            "min_price_per_kg": 86000,
            "shipping_cost": 150000,
            "eta_days": 1,
            "style": "Cepat setuju, diskon bertahap kecil",
        },
        {
            "id": "tanigrosir",
            "name": "TaniGrosir",
            "card_url": "/a2a/supplier-tanigrosir/agent.json",
            "min_price_per_kg": 79000,
            "shipping_cost": 250000,
            "eta_days": 3,
            "style": "Awalnya tinggi, turun signifikan di putaran 2-3",
        },
        {
            "id": "mitraroast",
            "name": "MitraRoast",
            "card_url": "/a2a/supplier-mitraroast/agent.json",
            "min_price_per_kg": 82000,
            "shipping_cost": 0,
            "eta_days": 2,
            "style": "Kaku di harga, tawarkan bonus/syarat kuantitas",
        },
    ]
