import os
from dotenv import load_dotenv
from supabase import create_client, Client

# Load the variables from the .env file
load_dotenv()

SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_KEY")

# Create the Supabase client
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# We create a dependency function to use in FastAPI
def get_supabase() -> Client:
    return supabase