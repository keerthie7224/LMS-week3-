import os
from supabase import create_client, Client
from dotenv import load_dotenv
from datetime import datetime

# Load env
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def borrow_book(member_id, book_id):
    try:
        # 1. Check stock
        book = sb.table("books").select("stock, title").eq("book_id", book_id).execute()
        if not book.data:
            print("⚠️ Book not found.")
            return

        stock = book.data[0]["stock"]
        title = book.data[0]["title"]

        if stock <= 0:
            print(f"❌ '{title}' is not available (out of stock).")
            return

        # 2. Decrease stock
        update_resp = sb.table("books").update({"stock": stock - 1}).eq("book_id", book_id).execute()
        if not update_resp.data:
            print("❌ Failed to update stock. Transaction aborted.")
            return

        # 3. Insert into borrow_records
        record = {
            "member_id": member_id,
            "book_id": book_id,
            "borrow_date": datetime.now().isoformat()
        }
        insert_resp = sb.table("borrow_records").insert(record).execute()
        if not insert_resp.data:
            # Rollback stock update
            sb.table("books").update({"stock": stock}).eq("book_id", book_id).execute()
            print("❌ Failed to create borrow record. Rolled back stock.")
            return

        print(f"✅ '{title}' borrowed successfully by member {member_id}.")

    except Exception as e:
        print("❌ Error in borrow transaction:", e)

if __name__ == "__main__":
    member_id = int(input("Enter member_id: ").strip())
    book_id = int(input("Enter book_id: ").strip())
    borrow_book(member_id, book_id)
