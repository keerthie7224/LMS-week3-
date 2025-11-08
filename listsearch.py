import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def list_books():
    resp = sb.table("books").select("*").execute()
    if resp.data:
        print("📚 Available Books:")
        for b in resp.data:
            print(f"ID:{b['book_id']} | {b['title']} by {b['author']} | Stock: {b['stock']}")
    else:
        print("⚠️ No books found.")

if __name__ == "__main__":
    list_books()

def search_books(field, value):
    resp = sb.table("books").select("*").ilike(field, f"%{value}%").execute()
    if resp.data:
        print(f"🔍 Books matching {field}='{value}':")
        for b in resp.data:
            print(f"{b['title']} by {b['author']} | Category: {b['category']} | Stock: {b['stock']}")
    else:
        print("⚠️ No matching books found.")

if __name__ == "__main__":
    field = input("Search by (title/author/category): ").strip()
    value = input(f"Enter {field} to search: ").strip()
    search_books(field, value)
def member_details(member_id):
    # Get member info
    member = sb.table("members").select("*").eq("member_id", member_id).execute()
    if not member.data:
        print("⚠️ Member not found.")
        return
    
    m = member.data[0]
    print(f"👤 Member: {m['name']} ({m['email']}) | Joined: {m['join_date']}")

    # Get borrowed books
    records = sb.table("borrow_records").select("*, books(title,author)").eq("member_id", member_id).execute()
    if records.data:
        print("\n📚 Borrowed Books:")
        for r in records.data:
            title = r['books']['title'] if r['books'] else "Unknown"
            author = r['books']['author'] if r['books'] else "Unknown"
            print(f"- {title} by {author} | Borrowed: {r['borrow_date']} | Returned: {r['return_date']}")
    else:
        print("ℹ️ No borrowed books.")

if __name__ == "__main__":
    member_id = int(input("Enter member_id: ").strip())
    member_details(member_id)