import json
from db import conn

def clean(v):
    if v is None:
        return None
    return v

with open("US_recipes_null.json", "r", encoding="utf-8") as f:
    data = json.load(f) 

cursor = conn.cursor()


for key, recipe in data.items():
    cursor.execute(
        """
        INSERT INTO recipes
        (continent, country, cuisine, title, rating, prep_time, cook_time, total_time, description, serves)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            recipe.get("Contient"),
            recipe.get("Country_State"),
            recipe.get("cuisine"),
            recipe.get("title"),
            clean(recipe.get("rating")),
            clean(recipe.get("prep_time")),
            clean(recipe.get("cook_time")),
            clean(recipe.get("total_time")),
            recipe.get("description"),
            recipe.get("serves")
        )
    )

conn.commit()
cursor.close()

print(" Recipes inserted successfully")


