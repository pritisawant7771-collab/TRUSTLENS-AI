from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/test-source", response_class=HTMLResponse)
def test_source():
    return """
    <html>
    <body>
        <h1>CodeTech Innovations</h1>
        <p>Organization: CodeTech Innovations</p>
        <p>Role: Python Developer Intern</p>
        <p>Deadline: 25 December 2026</p>
        <p>Contact: careers@codetech.example</p>
    </body>
    </html>
    """