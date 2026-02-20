from langchain_core.tools import tool
from schemas.products import ProductCreate
from database import supabase 

# --- 1. CREATE ---
@tool(args_schema=ProductCreate)
def add_new_product(name: str, base_price: float, vendor_id: str, description: str = None, category: str = None) -> str:
    """Use this tool to add a new product to a vendor's catalog."""
    try:
        data = {
            "name": name, 
            "base_price": base_price, 
            "vendor_id": str(vendor_id), 
            "description": description, 
            "category": category
        }
        response = supabase.table("products").insert(data).execute()
        return f"Success! Added {name} to the database with Product ID: {response.data[0]['id']}"
    except Exception as e:
        print(f"\n❌ SUPABASE ERROR: {str(e)}\n")
        return f"Database error: {str(e)}"

# --- 2. READ ---
@tool
def get_vendor_products(vendor_id: str) -> str:
    """Use this tool to fetch all products that belong to the current vendor."""
    try:
        response = supabase.table("products").select("id, name, base_price, category").eq("vendor_id", vendor_id).execute()
        if not response.data:
            return "You currently have no products in your catalog."
        
        # Format explicitly for the LLM to parse
        catalog = "\n".join([f"Name: '{p['name']}' | EXACT_PRODUCT_ID: {p['id']} | Price: {p['base_price']}" for p in response.data])
        return f"Here is your current catalog. Extract the EXACT_PRODUCT_ID to use in other tools:\n{catalog}"
    except Exception as e:
        print(f"\n❌ SUPABASE ERROR: {str(e)}\n")
        return f"Database error: {str(e)}"

# --- 3. UPDATE ---
@tool
def update_product(product_id: str, vendor_id: str, name: str = None, base_price: float = None, description: str = None, category: str = None) -> str:
    """Use this tool to update ANY detail of an existing product (name, price, description, etc). 
    CRITICAL: If the user only gives you the old product name, you MUST use get_vendor_products first to find its exact product_id!
    """
    try:
        update_data = {}
        if name: update_data["name"] = name
        if base_price: update_data["base_price"] = base_price
        if description: update_data["description"] = description
        if category: update_data["category"] = category
        
        if not update_data:
            return "Error: You didn't provide any new information to update."

        response = supabase.table("products").update(update_data).eq("id", product_id).eq("vendor_id", vendor_id).execute()
        
        if not response.data:
            return "Error: Product not found or you don't have permission to edit it."
        return f"Success! The product has been updated."
    except Exception as e:
        print(f"\n❌ SUPABASE ERROR: {str(e)}\n")
        return f"Database error: {str(e)}"

# --- 4. DELETE ---
@tool
def delete_product(product_id: str, vendor_id: str) -> str:
    """Use this tool to permanently delete a product from the catalog. 
    CRITICAL: If the user only gives you the product name, you MUST use get_vendor_products first to find its exact product_id!"""
    try:
        response = supabase.table("products").delete().eq("id", product_id).eq("vendor_id", vendor_id).execute()
        if not response.data:
            return "Error: Product not found or you don't have permission to delete it."
        return "Success! The product has been deleted."
    except Exception as e:
        print(f"\n❌ SUPABASE ERROR: {str(e)}\n")
        return f"Database error: {str(e)}"

# --- EXPORT ALL TOOLS ---
catalog_tools = [
    add_new_product, 
    get_vendor_products, 
    update_product, 
    delete_product
]