from supabase import create_client

SUPABASE_URL = "https://fpobiggqrhmuxmdgdakm.supabase.co"
SUPABASE_KEY = "sb_publishable_oXY_5uMyjJJhhtvUF8lU6Q_fYigl6cG"

supabase = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)
