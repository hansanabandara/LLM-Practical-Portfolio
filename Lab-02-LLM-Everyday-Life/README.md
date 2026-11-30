# Lab 02: AI in Everyday Challenges (Group 3 - The Food Waster)

Product design and local web prototype for **FoodLoop**, an AI-assisted personal food management and campus surplus marketplace app built for PUSL3205 (Large Language Models and Generative AI).

## Objective

Apply an LLM as a product-development partner to solve an everyday university student challenge. For Group 3 (The Food Waster), the goal was to design a practical product that reduces unnecessary student food waste while helping other students find affordable food.

## Tasks and Implementation

We used an LLM to brainstorm the product concept, refine the system architecture, define the core data tables, and build a mobile-first local prototype (`prototype/index.html`).

The FoodLoop workflow connects six main parts:

1. **Mobile App & Food Inventory:** Students log groceries by taking a photo, scanning a barcode, or entering items manually with purchase and best-before dates. They then mark quantities as used or wasted.
2. **AI / ML Layer:** Designed around food recognition (photo/OCR/barcode), a Random Forest Regressor to predict expected waste from purchase and usage history, a recommendation engine for next-shop quantities, and an LLM recipe assistant that suggests meals from ingredients already in the inventory.
3. **Services & User Outputs:** In-app expiry reminders, recipe ideas, purchase recommendations (e.g., suggesting 6-7 bananas instead of 10 if 4 are repeatedly wasted), and a use/waste dashboard.
4. **Surplus Marketplace:** Lets students list suitable excess food for free or affordable prices (e.g., Rs. 100-300) with expiry and food-safety controls so other students can discover and request items.

To test the user flow, we built a standalone single-file prototype in `prototype/index.html` using HTML, CSS, and vanilla JavaScript with `localStorage` persistence. It supports adding items, logging usage/waste, filtering inventory, viewing rule-based recipe matches, exporting food logs to CSV, and testing local marketplace listings.

## Results and Evidence

The deliverables for this lab are stored in this folder:

- Presentation slides covering the problem, architecture, learning cycle, and surplus marketplace.
- Mobile-first prototype in `prototype/index.html` (with its own usage notes in `prototype/README.md`).
- Group documentation in `group-activity/group-members.md`, `group-activity/activity-outcomes.md`, and `group-activity/discussion-summary.md`.
- Screenshots in `screenshots/` (add your captured PNG/JPG files below):
  - `screenshots/prototype-home.png` - Home dashboard and use-soon reminders
  - `screenshots/prototype-inventory.png` - Inventory tracking and used/waste logging
  - `screenshots/prototype-share.png` - Surplus marketplace listings
  - `screenshots/slides-overview.png` - FoodLoop presentation slides

## Observations

Using an LLM sped up early ideation, helped structure the five core data tables (`Users`, `Food_Items`, `Food_Usage`, `Food_Waste`, `Marketplace`), and made it fast to iterate on the mobile UI in `prototype/index.html`.

The main limitation is that the current prototype runs entirely in the browser using `localStorage`. Features like automatic photo recognition, a live LLM for custom recipes, a trained Random Forest model, real buyer/seller messaging, and scheduled push notifications are not connected yet. Keeping the scope realistic for a 2-3 minute presentation required separating what works locally right now from what would need a backend later.

## Learning Outcomes

- Used an LLM effectively as a product-development partner to go from a broad problem statement to a concrete system architecture and UI.
- Learned how to combine different AI approaches in one product (structured ML for waste prediction vs. an LLM for flexible recipe generation).
- Practiced rapid front-end prototyping and documenting system limitations clearly.