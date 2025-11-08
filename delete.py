import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load env
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def delete_member(member_id):
    # Check if member has borrowed books
    borrowed = sb.table("borrow_records").select("*").eq("member_id", member_id).is_("return_date", None).execute()
    if borrowed.data:
        print("⚠️ Cannot delete member — they still have borrowed books.")
        return

    # Delete member
    resp = sb.table("members").delete().eq("member_id", member_id).execute()
    if resp.data:
        print(f"✅ Member deleted: {resp.data}")
    else:
        print("⚠️ No member found with that ID.")

if __name__ == "__main__":
    member_id = int(input("Enter member_id to delete: ").strip())
    delete_member(member_id)
    
def delete_book(book_id):
    # Check if book is borrowed and not yet returned
    borrowed = sb.table("borrow_records").select("*").eq("book_id", book_id).is_("return_date", None).execute()
    if borrowed.data:
        print("⚠️ Cannot delete book — it is currently borrowed.")
        return

    # Delete book
    resp = sb.table("books").delete().eq("book_id", book_id).execute()
    if resp.data:
        print(f"✅ Book deleted: {resp.data}")
    else:
        print("⚠️ No book found with that ID.")

if __name__ == "__main__":
    book_id = int(input("Enter book_id to delete: ").strip())
    delete_book(book_id)
