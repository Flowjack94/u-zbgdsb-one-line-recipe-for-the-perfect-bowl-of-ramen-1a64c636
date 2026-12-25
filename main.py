import os
LINE = "Simmer 500ml chicken stock 10m with ginger, garlic, shiitake; whisk 2 tbsp miso, 1 tbsp soy, 1 tsp sesame oil; boil fresh ramen 90s; top 6.5-min egg, scallions, chili crisp; trick: lemon over hot fat."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and chr(10) not in LINE and LINE.endswith(".")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
