from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_engine import analyze_career

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Student(BaseModel):
    name: str
    branch: str
    skills: str
    interests: str
    dream: str

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.post("/analyze")
def analyze(student: Student):
    return analyze_career(student.dict())
