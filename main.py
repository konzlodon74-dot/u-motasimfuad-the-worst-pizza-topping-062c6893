import os

LINE = "Our pizza is topped with lukewarm gas-station sushi and crushed mint cough drops — it tastes like a cold you can reheat and share."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
