# -*- coding: utf-8 -*-
"""Zero-dependency analyzer for Naver SmartStore & BrandStore variant stock and NPay net-effective pricing."""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

def analyze_smartstore_data():
    p_det = os.path.join(HERE, "data", "naver_smartstore_sku_variant_stock_800skus.csv")
    with open(p_det, "r", encoding="utf-8-sig") as f:
        det = list(csv.DictReader(f))
    multi_var = sum(1 for r in det if int(float(r["variant_option_count"] or 0)) > 0)
    brand_1p = sum(1 for r in det if r["store_type"] == "Naver_BrandStore_1P")
    print(f"[SmartStore Detail Data] {len(det)} active SKUs | BrandStore 1P: {brand_1p} | Multi-Variant SKUs: {multi_var}")

    p_ben = os.path.join(HERE, "data", "naver_smartstore_coupon_npay_netprice_800skus.csv")
    with open(p_ben, "r", encoding="utf-8-sig") as f:
        ben = list(csv.DictReader(f))
    avg_sub = sum(float(r["effective_total_subsidy_pct"] or 0) for r in ben) / max(len(ben), 1)
    print(f"[SmartStore NPay Net-Price Data] {len(ben)} active SKUs | Mean Coupon+NPay Subsidy Depth: {avg_sub:.2f}%")

if __name__ == "__main__":
    analyze_smartstore_data()
