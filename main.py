from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ProjectDetails(BaseModel):
    projectName: str
    description: str
    techStack: list
    license: str

@app.post("/generate")
async def generate_readme(data: ProjectDetails):
    prompt = f"""
    Write a highly professional GitHub README.md for a project called '{data.projectName}'.
    Description: {data.description}
    Tech Stack: {', '.join(data.techStack)}
    License: {data.license}
    
    Include sections for Features, Installation, Usage, and Contributing. Use crisp Markdown formatting.
    """
    
    ollama_payload = {
        "model": "quen2.5-coder:1.5b", 
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post("http://localhost:11434/api/generate", json=ollama_payload)
        response_data = response.json()
        return {"markdown": response_data.get("response", "No response from model.")}
    except Exception as e:
        return {"error": f"Failed to connect to local Ollama instance: {str(e)}"}
