from database import create_tables
from auth import create_user

create_tables()

create_user("admin", "admin123", "ADMIN")
create_user("analyst", "analyst123", "ANALYST")

print("Users created")
