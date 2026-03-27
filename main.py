from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI(title="نظام تصنيف العملاء الذكي لزكريا")

# تعريف البيانات التي سيتلقاها السيرفر من n8n أو أي موقع
class Lead(BaseModel):
    name: str
    email: EmailStr
    budget: float
    project_type: str  # نوع المشروع (مثلاً: AI, Web, Automation)

@app.get("/")
def home():
    return {"status": "Online", "message": "Welcome to Zakaria's AI Automation API"}

@app.post("/analyze")
def analyze_lead(lead: Lead):
    # منطق التقييم (Logic) الذي يثبت احترافيتك
    priority = "Low"
    if lead.budget > 5000:
        priority = "High"
    elif lead.budget > 2000:
        priority = "Medium"
    
    # رسالة مخصصة بناءً على نوع المشروع
    recommendation = f"Assign to {lead.project_type} Specialist"
    
    return {
        "candidate_name": lead.name,
        "evaluation": priority,
        "next_step": recommendation,
        "system_note": "Processed by Zakaria's Python Engine"
    }