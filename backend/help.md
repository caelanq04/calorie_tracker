core/db.py → Provides Base and DB session for models/user.py.

models/user.py → Defines User model with role.

schemas/user.py → Defines Pydantic schemas for API I/O.

services/user_manager.py → Implements UserManager and get_user_manager.

auth/backend.py → Configures JWT auth backend.

main.py → Wires FastAPIUsers with your model, schemas, manager, and backend, then mounts routers.
