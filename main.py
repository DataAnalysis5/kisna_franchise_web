from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import motor.motor_asyncio
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# MongoDB connection
client = motor.motor_asyncio.AsyncIOMotorClient("mongodb://localhost:27017")
db = client.kisnafranchise
collection = db.inquiries

templates = Jinja2Templates(directory="templates")
templates.env.globals['asset'] = lambda x: x

@app.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/submit", response_class=HTMLResponse)
async def submit_form(
    request: Request,
    full_name: str = Form(None),
    phone_number: str = Form(None),
    email_address: str = Form(None),
    state: str = Form(None),
    city: str = Form(None),
    pincode: str = Form(None),
    budget: str = Form(None),
    age_group: str = Form(None),
    business_turnover: str = Form(None),
    senddata: str = Form(None),
):
    # Save to MongoDB
    inquiry = {
        "full_name": full_name,
        "phone_number": phone_number,
        "email_address": email_address,
        "state": state,
        "city": city,
        "pincode": pincode,
        "budget": budget,
        "age_group": age_group,
        "business_turnover": business_turnover,
        "form_source": senddata
    }
    await collection.insert_one(inquiry)
    
    # Return a success message or redirect back
    return templates.TemplateResponse("index.html", {
        "request": request,
        "success": True,
        "message": "Thank you for your interest! We will get back to you soon."
    })
