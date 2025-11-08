import os
from supabase import create_client, Client
from dotenv import load_dotenv

# Load env
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def update_book_stock(book_id, new_stock):
    resp = sb.table("books").update({"stock": new_stock}).eq("book_id", book_id).execute()
    if resp.data:
        print(f"✅ Updated book stock: {resp.data}")
    else:
        print("⚠️ No book found with that ID.")

if __name__ == "__main__":
    book_id = int(input("Enter book_id: ").strip())
    new_stock = int(input("Enter new stock value: ").strip())
    update_book_stock(book_id, new_stock)
    
def update_member_email(member_id, new_email):
    resp = sb.table("members").update({"email": new_email}).eq("member_id", member_id).execute()
    if resp.data:
        print(f"✅ Updated member email: {resp.data}")
    else:
        print("⚠️ No member found with that ID.")

if __name__ == "__main__":
    member_id = int(input("Enter member_id: ").strip())
    new_email = input("Enter new email: ").strip()
    update_member_email(member_id, new_email)