import matplotlib.pyplot as plt
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType

# ==========================================================
# PART 1: Start PySpark
# ==========================================================
spark = SparkSession.builder \
    .appName("PRCE-002 Snack Analysis") \
    .master("local[*]") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")
print("1. PySpark started successfully!")


# ==========================================================
# PART 2: Load the 3 CSV files directly into PySpark
# ==========================================================
mcd_df = spark.read.csv("data/menu.csv", header=True, inferSchema=True)
sb_food_df = spark.read.csv("data/starbucks-menu-nutrition-food.csv", header=True, inferSchema=True)
sb_drink_df = spark.read.csv("data/starbucks_drinkMenu_expanded.csv", header=True, inferSchema=True)

print("2. All 3 CSV datasets loaded!")
print(f"   McDonald's rows: {mcd_df.count()}")
print(f"   Starbucks Food rows: {sb_food_df.count()}")
print(f"   Starbucks Drinks rows: {sb_drink_df.count()}")


# ==========================================================
# PART 3: Inspect the data
# ==========================================================
print("\n--- McDonald's First 3 Rows ---")
mcd_df.show(3)

print("\n--- Starbucks Drinks First 3 Rows ---")
sb_drink_df.show(3)


# ==========================================================
# PART 4: Clean the data & line up the columns
# ==========================================================

# 4a. Clean McDonald's
mcd_clean = mcd_df.select(
    F.lit("McDonald's").alias("brand"),
    F.col("Item").alias("item"),
    F.col("Calories").cast(DoubleType()).alias("calories"),
    F.col("Total Fat").cast(DoubleType()).alias("fat_g"),
    F.col("Sugars").cast(DoubleType()).alias("sugar_g"),
    F.col("Sodium").cast(DoubleType()).alias("sodium_mg"),
    F.col("Protein").cast(DoubleType()).alias("protein_g"),
    F.col("Dietary Fiber").cast(DoubleType()).alias("fiber_g")
)

# 4b. Clean Starbucks Food (first column is the item name)
food_item_col = sb_food_df.columns[0]
sb_food_clean = sb_food_df.select(
    F.lit("Starbucks Food").alias("brand"),
    F.col(food_item_col).alias("item"),
    F.col("Calories").cast(DoubleType()).alias("calories"),
    F.col("Fat (g)").cast(DoubleType()).alias("fat_g"),
    F.lit(None).cast(DoubleType()).alias("sugar_g"),
    F.lit(None).cast(DoubleType()).alias("sodium_mg"),
    F.col("Protein (g)").cast(DoubleType()).alias("protein_g"),
    F.col("Fiber (g)").cast(DoubleType()).alias("fiber_g")
)

# 4c. Clean Starbucks Drinks (fix '2024-03-02' or '3 2' -> 3.2)
sb_drink_fixed = sb_drink_df.withColumn(
    "Total Fat (g)",
    F.when(
        F.col("Total Fat (g)").cast("string").contains("2024-03-02"),
        F.lit(3.2)
    ).otherwise(
        F.regexp_replace(F.col("Total Fat (g)").cast("string"), " ", ".").cast(DoubleType())
    )
)

sb_drink_clean = sb_drink_fixed.select(
    F.lit("Starbucks Drinks").alias("brand"),
    F.col("Beverage").alias("item"),
    F.col("Calories").cast(DoubleType()).alias("calories"),
    F.col("Total Fat (g)").cast(DoubleType()).alias("fat_g"),
    F.col("Sugars (g)").cast(DoubleType()).alias("sugar_g"),
    F.col("Sodium (mg)").cast(DoubleType()).alias("sodium_mg"),
    F.col("Protein (g)").cast(DoubleType()).alias("protein_g"),
    F.col("Dietary Fibre (g)").cast(DoubleType()).alias("fiber_g")
)

# 4d. Stack all 3 tables together into ONE table
all_data = mcd_clean.unionByName(sb_food_clean).unionByName(sb_drink_clean)
print("\n4. Data cleaned and combined!")


# ==========================================================
# PART 5: Analyze — Calculate Averages per Brand
# ==========================================================
summary = all_data.groupBy("brand").agg(
    F.count("*").alias("total_items"),
    F.round(F.avg("calories"), 2).alias("avg_calories"),
    F.round(F.avg("fat_g"), 2).alias("avg_fat_g"),
    F.round(F.avg("sugar_g"), 2).alias("avg_sugar_g"),
    F.round(F.avg("sodium_mg"), 2).alias("avg_sodium_mg"),
    F.round(F.avg("protein_g"), 2).alias("avg_protein_g"),
    F.round(F.avg("fiber_g"), 2).alias("avg_fiber_g")
)

print("\n=== FINAL BRAND COMPARISON ===")
summary.show()


# ==========================================================
# PART 6: Find Top 10 Healthiest Items per Brand
# ==========================================================
for b in ["McDonald's", "Starbucks Food", "Starbucks Drinks"]:
    print(f"\n=== Top 10 Healthiest Items: {b} ===")
    all_data.filter(F.col("brand") == b) \
        .orderBy("calories", "fat_g", "sugar_g", "sodium_mg") \
        .show(10, truncate=False)


# ==========================================================
# PART 7: Make a Simple Bar Chart
# ==========================================================
summary_pd = summary.toPandas()

plt.bar(summary_pd["brand"], summary_pd["avg_calories"], color=["red", "green", "darkgreen"])
plt.title("Average Calories: McDonald's vs Starbucks")
plt.ylabel("Average Calories (kcal)")
plt.savefig("avg_calories_chart.png")
print("\n7. Chart saved as avg_calories_chart.png!")

spark.stop()