from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from docx import Document

# =========================
# Gemini Client
# =========================

client = genai.Client(api_key="API-KEY")

# =========================
# FastAPI App
# =========================

app = FastAPI(title="AI Business Document Generator")

# =========================
# Request Schema
# =========================

class UserRequest(BaseModel):
    request: str

# =========================
# Planner Agent
# =========================

def create_plan(user_request: str) -> str:
    try:
        prompt = f"""
You are an autonomous planning agent.

Break the user request into step-by-step tasks.

User Request:
{user_request}

Return only a numbered list:
1. Understand the Request
2. Create document outline
3. Write content
4. Review content
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text or "Plan generation failed"

    except Exception as e:
        return f"Plan error: {str(e)}"

# =========================
# Executor Agent
# =========================

def execute_plan(user_request: str, plan: str) -> str:
    try:
        prompt = f"""
You are a professional business proposal writer.

Follow this plan strictly:

{plan}

User Request:
{user_request}

Write a structured business proposal with:
- Executive Summary
- Objectives
- Proposed Solution
- Benefits
- Timeline
- Budget
- Conclusion
"""

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text or "Proposal generation failed"

    except Exception as e:
        return f"Execution error: {str(e)}"

# =========================
# DOCX Generator
# =========================

def save_to_docx(content: str, filename: str = "proposal.docx"):
    doc = Document()
    doc.add_heading("Business Proposal", level=1)
    doc.add_paragraph(content)
    doc.save(filename)
    return filename

# =========================
# API Endpoint
# =========================

@app.post("/agent")
def agent(data: UserRequest):

    # Step 1: Planning
    plan = create_plan(data.request)

    # Step 2: Execution
    proposal = execute_plan(data.request, plan)

    # Step 3: Save DOCX
    filename = save_to_docx(proposal)

    return {
        "status": "success",
        "plan": plan,
        "document": filename
    }