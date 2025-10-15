# app/routes/auth_route.py

import logging
from fastapi import APIRouter, HTTPException, Depends, status, Form
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.config import supabase

# ------------------------------------------------------------------------------
# 🧠 Logging Setup
# ------------------------------------------------------------------------------
logger = logging.getLogger("auth_logger")
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# ------------------------------------------------------------------------------
# 🚀 Initialize Router
# ------------------------------------------------------------------------------
router = APIRouter(prefix="/auth", tags=["Authentication"])
security = HTTPBearer(auto_error=False)

# ------------------------------------------------------------------------------
# 🧩 SIGNUP ROUTE
# ------------------------------------------------------------------------------
@router.post("/signup")
def signup(email: str = Form(...), password: str = Form(...), role: str = Form("authenticated")):
    """
    Registers a new user in Supabase Auth and assigns a role in metadata.
    """
    try:
        result = supabase.auth.sign_up({"email": email, "password": password})
        if not result.user:
            raise HTTPException(status_code=400, detail="Signup failed: No user returned")

        user_id = result.user.id

        # ✅ Update metadata with user role
        supabase.auth.admin.update_user_by_id(
            user_id,
            {"user_metadata": {"role": role.lower()}}
        )

        logger.info(f"✅ User signed up: {email}, role={role}")
        return {
            "message": f"User '{email}' registered successfully as {role}",
            "user_id": user_id,
            "role": role
        }

    except Exception as e:
        logger.error(f"❌ Signup error: {e}")
        raise HTTPException(status_code=400, detail=f"Signup failed: {str(e)}")

# ------------------------------------------------------------------------------
# 🔑 LOGIN ROUTE
# ------------------------------------------------------------------------------
@router.post("/login")
def login(email: str = Form(...), password: str = Form(...)):
    """
    Logs in user and returns tokens + role metadata.
    """
    try:
        result = supabase.auth.sign_in_with_password({"email": email, "password": password})
        session = result.session

        if not session:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        role = (result.user.user_metadata or {}).get("role", "authenticated")
        logger.info(f"✅ Login successful for {email} (role={role})")

        return {
            "access_token": session.access_token,
            "refresh_token": session.refresh_token,
            "user_id": result.user.id,
            "role": role,
        }

    except Exception as e:
        logger.error(f"❌ Login error for {email}: {e}")
        raise HTTPException(status_code=401, detail=f"Login failed: {str(e)}")

# ------------------------------------------------------------------------------
# 🔁 UPDATE ROLE ROUTE
# ------------------------------------------------------------------------------
@router.post("/update_role")
def update_role(email: str = Form(...), role: str = Form(...)):
    """
    Manually update a user's role in Supabase.
    Use this to promote/demote users (e.g., authenticated → doctor).
    """
    try:
        # Fetch user by email
        user_list = supabase.auth.admin.list_users()
        target_user = None

        for u in user_list.users:
            if u.email == email:
                target_user = u
                break

        if not target_user:
            raise HTTPException(status_code=404, detail=f"No user found for {email}")

        supabase.auth.admin.update_user_by_id(
            target_user.id,
            {"user_metadata": {"role": role.lower()}}
        )

        logger.info(f"✅ Updated role for {email} → {role}")
        return {"message": f"User role updated to {role}", "email": email}

    except Exception as e:
        logger.error(f"❌ Role update error: {e}")
        raise HTTPException(status_code=400, detail=f"Role update failed: {str(e)}")

# ------------------------------------------------------------------------------
# 🔍 VERIFY TOKEN FUNCTION
# ------------------------------------------------------------------------------
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Verifies the Supabase JWT and extracts user data + role.
    """
    if credentials is None:
        logger.warning("⚠️ Missing Authorization header")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authorization header missing. Please include: Bearer <token>",
        )

    token = credentials.credentials
    logger.info(f"🧾 Token received (first 40 chars): {token[:40]}...")

    try:
        res = supabase.auth.get_user(token)
        logger.info(f"🔍 Supabase get_user() raw response: {res}")

        user = res.user
        if not user:
            logger.error("❌ Supabase returned no user.")
            raise HTTPException(status_code=401, detail="Invalid or expired token")

        role = (user.user_metadata or {}).get("role", "authenticated").lower()

        logger.info(f"✅ Token verified for {user.email} (role={role})")

        # DEBUG PRINT for visibility
        print("✅ Verified Token User:", user.email)
        print("🧠 Role:", role)
        print("📦 Metadata:", user.user_metadata)

        return {"id": user.id, "email": user.email, "role": role, "metadata": user.user_metadata}

    except Exception as e:
        logger.error(f"❌ Token verification failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Token verification failed: {str(e)}",
        )

# ------------------------------------------------------------------------------
# 🧰 ROLE CHECK FUNCTION
# ------------------------------------------------------------------------------
def role_required(required_role: str, user: dict):
    """
    Enforces that the authenticated user has the correct role.
    """
    user_role = user.get("role", "").lower()

    if user_role != required_role.lower():
        logger.warning(f"🚫 Access denied for {user.get('email')} (has={user_role}, required={required_role})")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Access denied. {required_role.capitalize()} role required.",
        )

    logger.info(f"✅ Role check passed for {user.get('email')} ({user_role})")
