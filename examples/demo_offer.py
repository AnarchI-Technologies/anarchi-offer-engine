from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from anarchi_offer_engine import Asset, Manifest, build_offer_ladder


manifest = Manifest(
    product_id="anarchi-visual-pack",
    product_name="AnarchI Visual Pack",
    base_price_usd=19.99,
    serial_number="ANX-DEMO-001",
    edition="corrupted",
    assets=(
        Asset("starting", "Starting Soon", 1920, 1080),
        Asset("overlay", "Main Overlay", 1920, 1080),
        Asset("alerts", "Event Alerts", 800, 200),
    ),
)

for offer in build_offer_ladder(manifest):
    print(f"{offer.sku}: ${offer.price_usd} - {offer.title}")
