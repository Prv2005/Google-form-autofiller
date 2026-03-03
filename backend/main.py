from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import form_routes

app = FastAPI()

# Allow Flutter connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(form_routes.router)

@app.get("/")
def home():
    return {"message": "Backend running"}