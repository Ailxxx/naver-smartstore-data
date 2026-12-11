# Naver SmartStore Data & BrandStore Inventory / NPay Price Data (naver-smartstore-data)

[![SmartStore Data Portal](https://img.shields.io/badge/SmartStore%20Data-kordatafeed.com-0284c7?style=flat-square)](https://kordatafeed.com)
[![Schema](https://img.shields.io/badge/Schema-30%20Detail%20Cols%20%2B%2026%20NPay%20Cols-10b981?style=flat-square)](https://kordatafeed.com/schema.html)
[![Zero-PII](https://img.shields.io/badge/Privacy-100%25%20Public%20Web%20%C2%B7%20Zero--PII-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)

Granular **Naver SmartStore data (`스마트스토어 데이터`)** and **Naver BrandStore (1P) data (`브랜드스토어 데이터`)** covering **SKU option/variant stock quantities**, 1-to-5 star review distributions, `[도착보장]` Arrival Guarantee fulfillment badges, and **1-KRW exact coupon + Naver Pay (NPay) loyalty rebate net-effective prices** — provided by **[KorDataFeed](https://kordatafeed.com)**.

- **Interactive 4-Table SmartStore Data Terminal:** https://kordatafeed.com
- **Technical Data Dictionary & API Reference:** https://kordatafeed.com/schema.html
- **Verified Datarade Storefront:** https://kordatafeed.mydatastorefront.com
- **Custom SmartStore / BrandStore Feeds & PoC:** `data@kordatafeed.com`

---

## Included Naver SmartStore & BrandStore Data Tables

| File | Active SKUs | Columns | Key Exclusive Attributes |
| :--- | ---: | ---: | :--- |
| `data/naver_smartstore_sku_variant_stock_800skus.csv` | `800` | `30` | `total_sku_stock_qty`, `variant_option_count`, `in_stock_variant_count`, **`variants_stock_breakdown_json` (option-level color/size stock)**, `avg_rating_5pt`, `is_naver_arrival_guaranteed` |
| `data/naver_smartstore_coupon_npay_netprice_800skus.csv` | `800` | `26` | 4-tier checkout waterfall: `gross_list_price_krw` → `seller_instant_discount_krw` → `optimal_coupon_discount_krw` → **NPay points (`npay_max_expected_pts`)** → **`buyer_net_effective_price_krw`** & `effective_total_subsidy_pct` |
| `smartstore_stock_analyzer.py` | — | — | Python analyzer computing 1P vs. 3P variant stock depth & NPay promotional subsidy rates |

## Quick Usage

```bash
python smartstore_stock_analyzer.py
```

Need full daily/hourly coverage across **600,000+ Naver SmartStore & BrandStore merchants** (`KRX: 035420`)? Visit **https://kordatafeed.com** or contact `data@kordatafeed.com`.
