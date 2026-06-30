--This project is a FastAPI-based AI system that takes a business query, processes it using Gemini LLM, and generates a structured Word document automatically.

--Features
-FastAPI REST API (/agent)
-Gemini 2.5 Flash integration
-Multi-step LLM pipeline (planning + execution)
-Automated business proposal generation
-Word document export (.docx)
-Engineering Improvement

--Implemented multi-step planning architecture:

-Step 1: LLM generates execution plan
-Step 2: Plan is used to generate final document

-This improves structure and reliability of output.

---Test Cases
---Simple Request

“Write a business proposal for a mobile app for students.”

--=Complex Request

“Create a business proposal for a startup. Choose a domain, define audience, and make assumptions.”