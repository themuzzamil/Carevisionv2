from fastapi import FastAPI
from app.routes import management_routes, doctor_routes, admin_routes, auth_route

app = FastAPI(title="CareVision Medical System API", version="1.0.0")

app.include_router(auth_route.router)  # <-- UNCOMMENT THIS LINE
app.include_router(management_routes.router)
app.include_router(doctor_routes.router)
app.include_router(admin_routes.router)

@app.get("/")
def root():
    return {"message": "Welcome to CareVision Medical System API (Auth Enabled)"}
