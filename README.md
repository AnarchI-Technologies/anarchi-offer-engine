# AnarchI Offer Engine

Standalone deterministic offer-ladder engine for AnarchI products.

Hardcoding freedom into the systems of tomorrow.

## Purpose

AnarchI Offer Engine turns a product manifest into a sellable starter/pro/studio offer ladder with deterministic pricing, deliverables, proof points, and upgrade paths.

This repo isolates a reusable business-logic asset from the broader Visual Systems product so it can be tested, reused, published, and claimed as its own working AnarchI system.

## What It Does

- Builds starter, pro, and studio offers from a manifest.
- Prices offers deterministically from base price, enabled assets, corruption/complexity premium, and tier multiplier.
- Produces stable SKUs from manifest identity and tier.
- Keeps proof points attached to each offer for investor/customer presentation.
- Uses only the Python standard library.

## Verify

```bash
python -m unittest discover -s tests -q
```

## Example

```bash
python examples/demo_offer.py
```

## Public Safety

This repo contains no customer data, credentials, private pricing contracts, or live sales records. It is a reusable deterministic productization primitive.
