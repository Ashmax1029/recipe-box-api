    2026-12-28

-GET /recipes — anonymous requester can read all recipes, including ones with is_public: false.
-POST /recipes — anonymous requester can create new recipes; server returns 201 and stores them.
-DELETE /recipes/4 — anonymous requester can delete a recipe; it disappears from later GET /recipes.


