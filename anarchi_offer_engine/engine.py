from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Literal


OfferTier = Literal["starter", "pro", "studio"]

TIER_MULTIPLIER: dict[OfferTier, float] = {
    "starter": 1.0,
    "pro": 1.9,
    "studio": 3.4,
}

TIER_LICENSE: dict[OfferTier, str] = {
    "starter": "Standard Commercial License",
    "pro": "Creator Studio Commercial License",
    "studio": "Agency / Team Deployment License",
}


@dataclass(frozen=True)
class Asset:
    asset_id: str
    name: str
    width: int
    height: int
    enabled: bool = True

    def deliverable_label(self) -> str:
        return f"{self.name} ({self.width}x{self.height})"


@dataclass(frozen=True)
class Manifest:
    product_id: str
    product_name: str
    base_price_usd: float
    serial_number: str
    edition: str
    assets: tuple[Asset, ...]


@dataclass(frozen=True)
class Offer:
    sku: str
    title: str
    tier: OfferTier
    price_usd: int
    license: str
    deliverables: tuple[str, ...]
    proof_points: tuple[str, ...]
    upgrade_path: str


def _enabled_assets(assets: Iterable[Asset]) -> tuple[Asset, ...]:
    return tuple(asset for asset in assets if asset.enabled)


def build_offer(manifest: Manifest, tier: OfferTier) -> Offer:
    enabled_assets = _enabled_assets(manifest.assets)
    complexity_premium = 8 if manifest.edition == "corrupted" else 0
    asset_premium = max(0, len(enabled_assets) - 3) * 4
    price = round((manifest.base_price_usd + complexity_premium + asset_premium) * TIER_MULTIPLIER[tier])

    return Offer(
        sku=f"{manifest.serial_number or manifest.product_id}-{tier}".upper(),
        title=f"{manifest.product_name} {tier.upper()} Pack",
        tier=tier,
        price_usd=price,
        license=TIER_LICENSE[tier],
        deliverables=tuple(asset.deliverable_label() for asset in enabled_assets),
        proof_points=(
            "Deterministic offer generated from versioned manifest inputs.",
            "Enabled deliverables validated before packaging.",
            "Tier rights and upgrade path remain explicit.",
        ),
        upgrade_path=(
            "Custom enterprise integration"
            if tier == "studio"
            else "Upgrade to the next tier for broader deployment rights."
        ),
    )


def build_offer_ladder(manifest: Manifest) -> tuple[Offer, Offer, Offer]:
    return (
        build_offer(manifest, "starter"),
        build_offer(manifest, "pro"),
        build_offer(manifest, "studio"),
    )
