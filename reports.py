import os
from supabase import create_client, Client
from dotenv import load_dotenv
from collections import Counter
from datetime import datetime, timedelta

# Load environment variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

# -----------------------------
# 1. Top 5 Most Borrowed Books
# -----------------------------
def top_borrowed_books():
    resp = sb.table("borrow_records").select("book_id").execute()
    if not resp.data:
        print("⚠️ No borrow records found.")
        return
    
    counts = Counter([r["book_id"] for r in resp.data])
    top_books = counts.most_common(5)
    
    print("\n📚 Top 5 Most Borrowed Books:")
    for book_id, borrow_count in top_books:
        book = sb.table("books").select("title, author").eq("book_id", book_id).execute()
        if book.data:
            b = book.data[0]
            print(f"- {b['title']} by {b['author']} → Borrowed {borrow_count} times")

# ----------------------------------------
# 2. Members with Overdue Books (>14 days)
# ----------------------------------------
def overdue_members():
    resp = sb.table("borrow_records").select("*, members(name,email)").is_("return_date", None).execute()
    if not resp.data:
        print("✅ No overdue books found.")
        return
    
    today = datetime.now()
    print("\n⚠️ Overdue Members (books not returned in >14 days):")
    for r in resp.data:
        borrow_date = datetime.fromisoformat(r["borrow_date"].replace("Z", "+00:00"))
        if today - borrow_date > timedelta(days=14):
            m = r["members"]
            print(f"- {m['name']} ({m['email']}) → Book ID {r['book_id']} borrowed on {borrow_date.date()}")

# -----------------------------------
# 3. Count Total Books per Member
# -----------------------------------
def borrowed_count_per_member():
    resp = sb.table("borrow_records").select("member_id").execute()
    if not resp.data:
        print("⚠️ No borrow records found.")
        return
    
    counts = Counter([r["member_id"] for r in resp.data])
    print("\n📊 Total Books Borrowed Per Member:")
    for member_id, borrow_count in counts.items():
        member = sb.table("members").select("name,email").eq("member_id", member_id).execute()
        if member.data:
            m = member.data[0]
            print(f"- {m['name']} ({m['email']}) → {borrow_count} books borrowed")

# -----------------------------
# Main Menu
# -----------------------------
if __name__ == "__main__":
    print("\n===== Library Reports =====")
    print("1. Top 5 Most Borrowed Books")
    print("2. Members with Overdue Books")
    print("3. Total Books Borrowed Per Member")
    
    choice = input("Choose a report (1-3): ").strip()
    
    if choice == "1":
        top_borrowed_books()
    elif choice == "2":
        overdue_members()
    elif choice == "3":
        borrowed_count_per_member()
    else:
        print("❌ Invalid choice.")
