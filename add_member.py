import os
from supabase import create_client, Client   # pip install supabase
from dotenv import load_dotenv               # pip install python-dotenv

# Load environment variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

# Create client
sb: Client = create_client(url, key)

def add_member(name, email):
    try:
        resp = sb.table("members").insert({
            "name": name,
            "email": email
        }).execute()

        if resp.data:
            print("✅ Member added successfully:", resp.data)
        else:
            print("⚠️ Insert failed:", resp)
    except Exception as e:
        print("❌ Error:", e)

if __name__ == "__main__":
    name = input("Enter member name: ").strip()
    email = input("Enter member email: ").strip()
    add_member(name, email)
