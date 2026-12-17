import pandas as pd
import random
from pathlib import Path

random.seed(42)

locations = ["BTM", "Koramangala", "Indiranagar", "Jayanagar",
             "HSR Layout", "Whitefield", "Marathahalli",
             "Electronic City", "JP Nagar", "MG Road"]

cuisines = ["North Indian", "South Indian", "Chinese", "Italian",
            "Continental", "Biryani", "Fast Food", "Desserts",
            "Pizza", "Cafe"]

restaurants = [
    "Spice Garden", "Urban Tadka", "Food Junction", "Royal Biryani",
    "Cafe Delight", "The Food Studio", "Green Bowl", "Pizza House",
    "Dragon Kitchen", "Taste Hub"
]

rows = []

for i in range(1200):
    rows.append({
        "restaurant_id": i + 1,
        "name": random.choice(restaurants) + " " + str(i + 1),
        "location": random.choice(locations),
        "cuisines": random.choice(cuisines),
        "rate": round(random.uniform(2.5, 5.0), 1),
        "votes": random.randint(5, 2500),
        "online_order": random.choice(["Yes", "No"]),
        "book_table": random.choice(["Yes", "No"]),
        "approx_cost": random.choice([200, 300, 400, 500, 600, 800, 1000]),
        "rest_type": random.choice(["Casual Dining", "Cafe", "Quick Bites", "Fine Dining"])
    })

df = pd.DataFrame(rows)
Path("dataset").mkdir(exist_ok=True)
df.to_csv("dataset/zomato.csv", index=False)

print("Dataset created:", df.shape)
