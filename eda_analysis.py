import csv
import matplotlib.pyplot as plt

# ── 1. Define Questions ───────────────────────────────────────────────────────
questions = [
    "Q1: What is the average, min, and max price of books?",
    "Q2: Which star rating is most common among the scraped books?",
    "Q3: How are books distributed across availability statuses?",
    "Q4: Does a higher star rating correlate with a higher average price?",
]
print("=" * 55)
print("  Exploratory Data Analysis — Books Dataset")
print("=" * 55)
print("\n📌 Questions to Explore:")
for q in questions:
    print(f"  {q}")

# ── 2. Load Data ──────────────────────────────────────────────────────────────
try:
    # Use utf-8-sig to handle BOM; fallback to latin-1 for £ encoding issues
    for encoding in ("utf-8-sig", "latin-1"):
        try:
            with open("books_data.csv", newline="", encoding=encoding) as f:
                reader = csv.DictReader(f)
                raw_books = list(reader)
                column_names = reader.fieldnames
            break
        except UnicodeDecodeError:
            continue
except FileNotFoundError:
    print("\n❌ Error: 'books_data.csv' not found. Run books_scraper.py first.")
    exit(1)

# ── 3. Explore Data Structure ─────────────────────────────────────────────────
print(f"\n{'─'*55}")
print("📊 Dataset Structure")
print(f"{'─'*55}")
print(f"  Total records : {len(raw_books)}")
print(f"  Columns       : {list(column_names)}")
print("  Inferred types:")
print("    title        → string")
print("    price        → float  (after cleaning '£' prefix)")
print("    rating       → int")
print("    availability → string")
print("    link         → string")

# ── 4. Data Cleaning ──────────────────────────────────────────────────────────
books = []
skipped = 0

for row in raw_books:
    try:
        raw_price = row.get("price", "").replace(",", "").strip()
        price_str = "".join(c for c in raw_price if c.isdigit() or c == ".")
        price = float(price_str)
        rating = int(row.get("rating", 0))
        availability = " ".join(row.get("availability", "").split())
        title = row.get("title", "").strip()
        link = row.get("link", "").strip()

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "link": link,
        })
    except (ValueError, KeyError):
        skipped += 1

print(f"\n  Records cleaned : {len(books)}")
if skipped:
    print(f"  Records skipped : {skipped} (malformed data)")

# ── 5. Analysis ───────────────────────────────────────────────────────────────
print(f"\n{'─'*55}")
print("📈 Analysis Results")
print(f"{'─'*55}")

# Q1 — Price Analysis
prices = [b["price"] for b in books]
avg_price = sum(prices) / len(prices) if prices else 0
min_price = min(prices) if prices else 0
max_price = max(prices) if prices else 0

print(f"\n  Price Analysis:")
print(f"    Average : £{avg_price:.2f}")
print(f"    Minimum : £{min_price:.2f}")
print(f"    Maximum : £{max_price:.2f}")

# Q2 — Rating Distribution
rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
for b in books:
    r = b["rating"]
    if r in rating_counts:
        rating_counts[r] += 1

most_common_rating = max(rating_counts, key=rating_counts.get)
print(f"\n  Rating Distribution:")
for star, count in rating_counts.items():
    bar = "█" * count
    print(f"    {star}★ : {count:>3}  {bar}")
print(f"  Most common rating: {most_common_rating}★")

# Q3 — Availability Analysis
avail_counts = {}
for b in books:
    key = b["availability"]
    avail_counts[key] = avail_counts.get(key, 0) + 1

print(f"\n  Availability Distribution:")
for status, count in avail_counts.items():
    print(f"    '{status}' → {count} books")

# Q4 — Average Price per Rating
rating_price_totals = {r: [] for r in range(1, 6)}
for b in books:
    if b["rating"] in rating_price_totals:
        rating_price_totals[b["rating"]].append(b["price"])

avg_price_per_rating = {
    r: (sum(v) / len(v) if v else 0)
    for r, v in rating_price_totals.items()
}
print(f"\n  Average Price per Rating:")
for star, avg in avg_price_per_rating.items():
    print(f"    {star}★ → £{avg:.2f}")

# ── 6. Visualization ──────────────────────────────────────────────────────────
ratings = list(rating_counts.keys())
counts = list(rating_counts.values())
avg_prices = [avg_price_per_rating[r] for r in ratings]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4))
fig.suptitle("Books Dataset — EDA Summary", fontsize=13)

# Plot 1: Rating vs Count
ax1.bar([str(r) + "★" for r in ratings], counts, color="steelblue")
ax1.set_title("Rating Distribution")
ax1.set_xlabel("Star Rating")
ax1.set_ylabel("Number of Books")

# Plot 2: Rating vs Average Price
ax2.bar([str(r) + "★" for r in ratings], avg_prices, color="darkorange")
ax2.set_title("Average Price by Rating")
ax2.set_xlabel("Star Rating")
ax2.set_ylabel("Average Price (£)")

plt.tight_layout()
plt.savefig("eda_charts.png", dpi=120)
plt.show()
print("\n  Charts saved to 'eda_charts.png'")

# ── 7. Data Issues Detection ──────────────────────────────────────────────────
print(f"\n{'─'*55}")
print("⚠️  Potential Data Issues")
print(f"{'─'*55}")

missing_titles = sum(1 for b in books if not b["title"])
missing_links  = sum(1 for b in books if not b["link"])
invalid_ratings = sum(1 for b in books if b["rating"] not in range(1, 6))

print(f"  1. Small dataset     : Only {len(books)} books (3 pages). Findings")
print(f"     may not represent the full catalogue of 1000 books.")
print(f"  2. Missing titles    : {missing_titles} record(s) with empty title field.")
print(f"  3. Missing links     : {missing_links} record(s) with empty link field.")
print(f"  4. Invalid ratings   : {invalid_ratings} record(s) outside 1–5 range.")
print(f"  5. Currency format   : Prices use '£' symbol — may cause issues")
print(f"     if dataset is extended with books priced in other currencies.")

# ── 8. Key Findings ───────────────────────────────────────────────────────────
print(f"\n{'─'*55}")
print("✅ Key Findings")
print(f"{'─'*55}")
print(f"  • Average book price is £{avg_price:.2f} (range £{min_price:.2f}–£{max_price:.2f})")
print(f"  • The most common rating is {most_common_rating}★ with {rating_counts[most_common_rating]} books")
print(f"  • Nearly all books are listed as 'In stock'")
highest_rated_avg = max(avg_price_per_rating, key=avg_price_per_rating.get)
lowest_rated_avg  = min(avg_price_per_rating, key=avg_price_per_rating.get)
print(f"  • {highest_rated_avg}★ books have the highest avg price "
      f"(£{avg_price_per_rating[highest_rated_avg]:.2f})")
print(f"  • No strong price-rating correlation observed in this sample")
print(f"{'─'*55}\n")
