import os
from supabase import create_client, Client
from dotenv import load_dotenv
from datetime import datetime

# Load env
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def return_book(record_id):
    try:
        # 1. Get borrow record
        record_resp = sb.table("borrow_records").select("book_id, return_date").eq("record_id", record_id).execute()
        if not record_resp.data:
            print("⚠️ Borrow record not found.")
            return
        
        record = record_resp.data[0]

        if record["return_date"]:
            print("ℹ️ This book was already returned.")
            return

        book_id = record["book_id"]

        # 2. Update borrow_records.return_date
        return_date = datetime.now().isoformat()
        update_record = sb.table("borrow_records").update({"return_date": return_date}).eq("record_id", record_id).execute()
        if not update_record.data:
            print("❌ Failed to update borrow record. Transaction aborted.")
            return

        # 3. Increase stock in books
        book_resp = sb.table("books").select("stock, title").eq("book_id", book_id).execute()
        if not book_resp.data:
            print("❌ Book not found. Rolling back return record.")
            # rollback return_date
            sb.table("borrow_records").update({"return_date": None}).eq("record_id", record_id).execute()
            return

        book = book_resp.data[0]
        new_stock = book["stock"] + 1
        update_stock = sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute()

        if not update_stock.data:
            print("❌ Failed to update stock. Rolling back return record.")
            # rollback return_date
            sb.table("borrow_records").update({"return_date": None}).eq("record_id", record_id).execute()
            return

        print(f"✅ Book '{book['title']}' returned successfully. Stock updated to {new_stock}.")

    except Exception as e:
        print("❌ Error in return transaction:", e)

if __name__ == "__main__":
    record_id = int(input("Enter borrow record_id to return: ").strip())
    return_book(record_id)
