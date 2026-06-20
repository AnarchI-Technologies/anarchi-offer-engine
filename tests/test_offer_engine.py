import unittest

from anarchi_offer_engine import Asset, Manifest, build_offer_ladder


class OfferEngineTests(unittest.TestCase):
    def manifest(self) -> Manifest:
        return Manifest(
            product_id="visual-demo",
            product_name="Visual Demo",
            base_price_usd=19.99,
            serial_number="ANX-001",
            edition="corrupted",
            assets=(
                Asset("starting", "Starting Soon", 1920, 1080),
                Asset("brb", "Be Right Back", 1920, 1080),
                Asset("overlay", "Overlay", 1920, 1080),
                Asset("offline", "Offline", 1920, 1080, enabled=False),
            ),
        )

    def test_builds_three_ordered_sellable_tiers(self):
        offers = build_offer_ladder(self.manifest())

        self.assertEqual([offer.tier for offer in offers], ["starter", "pro", "studio"])
        self.assertLess(offers[0].price_usd, offers[1].price_usd)
        self.assertLess(offers[1].price_usd, offers[2].price_usd)

    def test_ignores_disabled_assets(self):
        offers = build_offer_ladder(self.manifest())

        self.assertEqual(len(offers[0].deliverables), 3)
        self.assertNotIn("Offline (1920x1080)", offers[0].deliverables)

    def test_sku_and_proof_points_are_stable(self):
        first = build_offer_ladder(self.manifest())
        second = build_offer_ladder(self.manifest())

        self.assertEqual(first, second)
        self.assertEqual(first[2].sku, "ANX-001-STUDIO")
        self.assertIn("Deterministic offer generated", first[0].proof_points[0])

    def test_studio_upgrade_path_is_enterprise(self):
        studio = build_offer_ladder(self.manifest())[2]

        self.assertEqual(studio.upgrade_path, "Custom enterprise integration")


if __name__ == "__main__":
    unittest.main()
