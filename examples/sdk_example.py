"""Costco scraper API: DataGuru Python SDK example.

Runs DataGuru's Costco APIs and prints the JSON they return:
  - Costco Product Details: $0.0032 per successful request ($3.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py costco-product-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def costco_product_details(dg):
    """Costco Product Details: Get product details from a Costco.com product URL, including price, ratings, features, specifications and images."""
    return dg.call(
        "costco-product-details",
        product_url="https://www.costco.com/p/-/costco-shop-card/10024438",
    )


EXAMPLES = {
    "costco-product-details": costco_product_details,
}
DEFAULT = ['costco-product-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
