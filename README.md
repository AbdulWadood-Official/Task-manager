# Task Manager
A full-stack task manager built with FastAPI, SQLite, and vanilla
JavaScript.
## Features
- Add, edit, complete, and delete tasks
- Tasks are saved in a SQLite database (survive refresh/restart)
- Input validation (empty tasks are rejected)
- Clean, responsive frontend — no framework needed
## Tech Stack
- **Backend:** FastAPI (Python)
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript
## Running Locally
1. Clone this repo and open the folder
2. Create and activate a virtual environment:
\`\`\`bash
python -m venv venv
source venv/bin/activate # Windows: venv\\Scripts\\activate
\`\`\`
3. Install dependencies:
\`\`\`bash
pip install -r backend/requirements.txt
\`\`\`
4. Run the server:
\`\`\`bash

cd backend
uvicorn main:app --reload
\`\`\`
5. Open your browser to `http://127.0.0.1:8000`
## Live Demo
[Add your deployed link here after Step 9]