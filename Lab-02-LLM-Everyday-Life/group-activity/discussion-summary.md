# Discussion Summary - Group 3

## Problem Exploration

We started by looking at why students waste food even when they are on a tight budget. The main causes we identified were buying multipacks or bulk items without tracking them, forgetting what is at the back of the fridge, not knowing what to cook with random leftover ingredients, and having no easy way to pass on extra food before leaving for the weekend or holidays.

## How We Used the LLM

We used an LLM throughout the session as a product-development partner:

- **Concept & Naming:** Tested several product angles and settled on **FoodLoop** to reflect the cycle of tracking food, learning from waste, and looping surplus back to other students.
- **Separating AI Roles:** During discussion, we realized an LLM should not do everything. We assigned structured numerical tasks (predicting expected waste from history) to a Random Forest Regressor, item entry to photo/OCR/barcode recognition, and flexible meal ideas to an LLM recipe assistant.
- **Prototyping:** Used the LLM to draft and refine the single-file mobile web prototype (`prototype/index.html`) so we could demonstrate the user journey during our 2-3 minute presentation.

## Key Design Decisions

- **Food Safety in the Marketplace:** Adding a peer-to-peer food marketplace raised concerns about spoiled or unsafe food. We decided listings must require a best-before date, condition label (Fresh, Unopened, Needs quick pickup), and clear pickup notes.
- **Honest Prototype Scope:** Instead of faking a live backend, we kept the prototype transparent about running locally in `localStorage` with rule-based recipe matching and sample marketplace listings, while documenting the full AI/ML architecture in the presentation slides.