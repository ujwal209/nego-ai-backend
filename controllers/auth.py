from fastapi import APIRouter, HTTPException
from database import supabase
from schemas.auth import UserLogin, TokenResponse

# We group these routes under the "Auth" tag for the Swagger UI
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin):
    try:
        auth_response = supabase.auth.sign_in_with_password({
            "email": credentials.email,
            "password": credentials.password
        })
        
        user_id = auth_response.user.id
        access_token = auth_response.session.access_token
        
        vendor_check = supabase.table("vendors").select("status").eq("id", user_id).execute()
        
        if not vendor_check.data or vendor_check.data[0]['status'] != 'approved':
            raise HTTPException(status_code=403, detail="Vendor account is pending.")

        return {
            "access_token": access_token,
            "vendor_id": user_id,
            "message": "Login successful!"
        }
        
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Login failed: {str(e)}")