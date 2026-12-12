#!/usr/bin/env python3
"""Packing List Generator - build a trip packing checklist by trip type.

Pick a trip type, number of days and climate; get a checked-off style
list with sensible quantities. Offline, stdlib only.
"""
import argparse

BASE = ["Passport / ID", "Phone charger", "Toothbrush & toothpaste",
        "Medications", "Sunglasses", "Water bottle", "Snacks",
        "Travel insurance documents", "Cash / cards"]
BY_TRIP = {
    "beach": ["Swimsuit", "Sunscreen (SPF 50)", "Beach towel", "Flip-flops",
              "Hat", "Waterproof phone pouch"],
    "mountain": ["Hiking boots", "Warm jacket", "Thermal layers", "Trekking poles",
                 "First-aid kit", "Headlamp", "Waterproof backpack cover"],
    "business": ["Formal shirt/blouse", "Blazer", "Laptop + charger", "Notebook & pen",
                 "Tie / formal shoes", "Presentation printouts"],
    "city": ["Comfortable walking shoes", "City map / offline maps", "Day bag",
             "Camera", "Light jacket", "Guidebook"],
    "winter": ["Heavy coat", "Gloves", "Woolen cap", "Scarf", "Thermal socks",
               "Lip balm", "Hand warmers"],
}
BY_CLIMATE = {
    "cold": ["Extra warm layers", "Gloves", "Hot-drink flask"],
    "hot": ["Extra water bottle", "Sunscreen", "Light cotton clothes"],
    "rainy": ["Umbrella", "Raincoat", "Waterproof shoe covers", "Dry bags"],
    "mild": ["Light jacket"],
}

def clothing_for_days(days):
    return [
        f"T-shirts / tops x {min(days, 7)}",
        f"Underwear x {min(days, 7)}",
        f"Socks x {min(days, 7)}",
        f"Trousers / shorts x {max(2, days // 2)}",
        "Sleepwear x 1 set",
    ]

def generate(trip, days, climate):
    items = list(BASE)
    items += BY_TRIP.get(trip, BY_TRIP["city"])
    items += BY_CLIMATE.get(climate, [])
    items += clothing_for_days(days)
    # De-duplicate, preserving order.
    seen, out = set(), []
    for it in items:
        if it.lower() not in seen:
            seen.add(it.lower()); out.append(it)
    return out

def main():
    p = argparse.ArgumentParser(description="Packing List Generator")
    p.add_argument("--trip", choices=sorted(BY_TRIP), default="city",
                   help="Trip type (default: city)")
    p.add_argument("--days", type=int, default=5, help="Trip length in days (default: 5)")
    p.add_argument("--climate", choices=sorted(BY_CLIMATE), default="mild",
                   help="Climate (default: mild)")
    args = p.parse_args()
    if args.days < 1:
        raise SystemExit("Error: --days must be at least 1.")
    items = generate(args.trip, args.days, args.climate)
    print(f"Packing list - {args.trip} trip, {args.days} days, {args.climate} climate")
    print(f"Total items: {len(items)}\n")
    for i, item in enumerate(items, 1):
        print(f"[ ] {i:2}. {item}")
    print("\nTip: tick items off as you pack them into your bag.")

if __name__ == "__main__":
    main()
