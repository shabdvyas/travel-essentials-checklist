# Travel Essentials Checklist

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Packing List Generator — trip-type, climate and trip-length aware packing checklist with quantities.

## Features

- Checklists for beach, mountain, business, city and winter trips
- Climate add-ons for cold, hot, rainy and mild weather
- Clothing quantities scaled to trip length
- De-duplicated, numbered checklist ready to tick off

## How to Run

```bash
python3 travel_essentials_checklist.py
```

```bash
python3 travel_essentials_checklist.py --trip beach --days 7 --climate hot
python3 travel_essentials_checklist.py --trip mountain --days 3 --climate cold
```

## Example Output

```
Packing list - city trip, 5 days, mild climate
Total items: 20

[ ]  1. Passport / ID
[ ]  2. Phone charger
[ ]  3. Toothbrush & toothpaste
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: https://shabdvyas.in
- GitHub: https://github.com/shabdvyas
