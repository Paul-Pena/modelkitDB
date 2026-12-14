import pymongo

# Connect to local MongoDB
client = pymongo.MongoClient("mongodb://root:M0d3l%24ar3co0!@localhost:27017/?authSource=admin")

# Database
db = client["mecha"]

# Collection
col = db["modelkits"]

# Helpler function to cleanly display find() results
def print_find(label, cursor):
    print(f"{label}")
    results = list(cursor)
    if not results:
        print(" No matching documents found.")
    else:
        for doc in results:
            print(f" {doc}")
    print()

# Insert one newly finished model kit into the database.
q1 = {
    "mecha_id": 61,
    "mechaname": "Aile Strike Gundam",
    "scale": "1/100",
    "brand": "Bandai",
    "build": "Finished",
    "series": [
      "Mobile Suit Gundam Seed",
      "Gundam"
    ]
}

# Execute Query
res1 = col.insert_one(q1)

# Display Query 
print("Q1:")
print(f" Acknowledged: {res1.acknowledged} | Inserted ID: {res1.inserted_id}\n")

# Find all model kits that come from the Mobile Suit Gundam Seed series.
q2 = {"series": "Mobile Suit Gundam Seed"}
print_find("Q2", col.find(q2))

# Find all model kits with the build status of in-progress and that are 1/144 scale.
q3 = {"build": "In-progress", "scale": "1/144"}
print_find("Q3", col.find(q3))

# Find all model kits at 1/100 scale or non scale.
q4 = {
  "$or": [
    {"scale": "1/100"},
    {"scale": "Non-scale"}
  ]
}
print_find("Q4", col.find(q4))

# Update the name of the model kit Aile Strike Gundam to Sword Strike Gundam.
q5_filter = {"mechaname": "Aile Strike Gundam"}
q5_update = {"$set": {"mechaname": "Sword Strike Gundam"}}
res5 = col.update_one(q5_filter, q5_update)

print("Q5:")
print(f" Matched: {res5.matched_count} | Modified: {res5.modified_count}\n")

# Remove the model kit with the mecha_id of 56.
q6 = {"mecha_id": 56}
res6 = col.delete_one(q6)

print("Q6:")
print(f" Deleted Count: {res6.deleted_count}\n")

# Query to look for all models with a mechname that starts with the letter D.
q7 = {"mechaname": {"$regex": "^D"}}
print_find("Q7", col.find(q7))

#Reflection
print("""Reflection:
I chose to use the NoSql MongoDB becasue of my previous experience with it. I tried to use MongoDB atlas to store data online and access 
it in a project from a previous semestar and stuggled a lot with it. However, I heard MongoDB is commonly used in web development. Since 
web development is something I'm interested in doing, I figured this would be the best database to use. Thanks to this experience I'm now
more confient in my ability to work with and use MongoDB and JSON data.""")