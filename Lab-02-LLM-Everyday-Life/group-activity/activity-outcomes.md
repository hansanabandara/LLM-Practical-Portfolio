# Activity Outcomes - FoodLoop

## Product Summary

- **Product Name:** FoodLoop
- **Target Users:** University students who overbuy groceries, forget stored food before it expires, or want affordable surplus food on campus.
- **Core Goal:** Reduce unnecessary student food waste by combining personal inventory tracking, smart purchase advice, recipe ideas, and local surplus sharing.

## Key Features Designed

1. **One-Record Food Tracking:** Log items via photo, barcode, or manual entry with quantity, purchase date, and best-before date, then update remaining stock by marking amounts used or wasted.
2. **Expiry Reminders:** Highlights items due within two days so students use them before they spoil.
3. **LLM Recipe Assistant:** Suggests simple recipes using ingredients already in the student's kitchen inventory.
4. **Smart Next-Purchase Advice:** Uses past purchase, usage, and waste cycles (e.g., buying 10 bananas, using 6, wasting 4) to recommend a better quantity next time.
5. **Surplus Marketplace:** Allows students to list suitable excess food for free or low cost (Rs. 100-300) with condition tags and best-before dates.

## System Architecture & Data Model

The designed system follows a continuous feedback loop: `Purchase -> Inventory -> Usage / waste -> AI/ML -> Recommendation -> User action -> New data`.

Five core data tables were defined to support this workflow:

- `Users` - Account details
- `Food_Items` - Item name, quantity bought, purchase and expiry dates
- `Food_Usage` - Quantity used and date
- `Food_Waste` - Quantity wasted, reason, and date
- `Marketplace` - Seller, quantity, price, condition, and status

## Prototype Deliverable

A working local web prototype was built in `prototype/index.html`. It implements the Home, Food Inventory, Recipes, Share (Marketplace), Insights, and Reminders views in a mobile-first layout, along with CSV export and sample data reset.