import sqlite3

conn = sqlite3.connect("bse_pharma_announcements.db")
cursor = conn.cursor()

print("\n--- VALIDATION CHECKS ---\n")

# 1. Total row count
cursor.execute("SELECT COUNT(*) FROM announcements")
print("Total rows:", cursor.fetchone()[0])

# 2. Row count per company
print("\nRows per company:")
cursor.execute("""
SELECT company_name, COUNT(*) 
FROM announcements 
GROUP BY company_name
""")
for row in cursor.fetchall():
    print(row)

# 3. Row count per year
print("\nRows per year:")
cursor.execute("""
SELECT year, COUNT(*) 
FROM announcements 
GROUP BY year
""")
for row in cursor.fetchall():
    print(row)

# 4. NULL checks
print("\nNULL checks:")
cursor.execute("SELECT COUNT(*) FROM announcements WHERE announced_at IS NULL")
print("announced_at NULL:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM announcements WHERE category IS NULL")
print("category NULL:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM announcements WHERE headline IS NULL")
print("headline NULL:", cursor.fetchone()[0])

# 5. Date range
print("\nDate range:")
cursor.execute("SELECT MIN(announced_at), MAX(announced_at) FROM announcements")
print(cursor.fetchone())

# 6. Category distribution
print("\nCategory distribution:")
cursor.execute("""
SELECT category, COUNT(*) 
FROM announcements 
GROUP BY category
ORDER BY COUNT(*) DESC
""")
for row in cursor.fetchall():
    print(row)

# 7. Duplicate check
print("\nDuplicate check:")
cursor.execute("""
SELECT COUNT(*) - COUNT(DISTINCT announcement_id) FROM announcements
""")
print("Duplicates:", cursor.fetchone()[0])

conn.close()