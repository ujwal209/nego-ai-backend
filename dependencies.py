from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from database import supabase

# This tells FastAPI to look for a "Bearer" token in the headers
security = HTTPBearer()

def get_current_vendor(credentials: HTTPAuthorizationCredentials = Security(security)) -> str:
    """
    Extracts the token from the header, asks Supabase who it belongs to, 
    and returns the secure vendor_id.
    """
    token = credentials.credentials
    try:
        # Ask Supabase to verify the token and get the user
        user_response = supabase.auth.get_user(token)
        
        if not user_response or not user_response.user:
            raise HTTPException(status_code=401, detail="Invalid or expired token")
            
        # Return the verified UUID (e.g., '2ef8927e-d93c-...')
        return user_response.user.id
        
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Authentication failed: {str(e)}")