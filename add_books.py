import os
from supabase import create_client, Client   # pip install supabase
from dotenv import load_dotenv               # pip install python-dotenv

# Load environment variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

# Create Supabase client
sb: Client = create_client(url, key)

def add_book(title, author, category, stock):
    try:
        resp = sb.table("books").insert({
            "title": title,
            "author": author,
            "category": category,
            "stock": stock
        }).execute()

        if resp.data:
            print("✅ Book added successfully:", resp.data)
        else:
            print("⚠️ Insert failed:", resp)
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    title = input("Enter book title: ").strip()
    author = input("Enter book author: ").strip()
    category = input("Enter book category: ").strip()
    stock = int(input("Enter stock: ").strip())
    add_book(title, author, category, stock)
