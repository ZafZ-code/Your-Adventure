# 🗺️ Choose Your Adventure and Build Your Outcome

A small web app where you pick a theme and an AI generates an interactive story. Your choices lead through different scenarios to different endings.

> 🎓 School project for the **Dynamic Web** course.

## ✨ Features

- Story generation based on a theme you choose
- Branching scenarios driven by your choices
- Multiple possible endings

## 📸 Screenshots

### Choosing a theme

![Choosing a theme](screenshots/theme.png)

### Generating the story

![Generating the story](screenshots/loading.png)

### Playing the story

![Playing the story](screenshots/story.png)

### Reaching an ending

![Reaching an ending](screenshots/ending.png)

## 🛠️ Tech Stack

| Layer    | Technologies |
|----------|--------------|
| Frontend | React, Vite, Axios |
| Backend  | Python, FastAPI, SQLAlchemy |
| AI       | LangChain, Google Gemini |
| Database | SQLite |

## ⚙️ How It Works

1. You choose a theme.
2. The backend creates a story generation job.
3. Gemini generates the story through LangChain.
4. The job status can be checked using its `job_id`.
5. The full story, with all its nodes and choices, is loaded and played.

## 📁 Project Structure

```
.
├── backend/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── components/
│       └── App.jsx
└── screenshots/
```

## 🚀 Getting Started

### Prerequisites

- Python
- [uv](https://docs.astral.sh/uv/)
- [Node.js](https://nodejs.org/) (includes `npm`)
- A [Google Gemini API key](https://aistudio.google.com/apikey)

### 1. Clone the repository

```bash
git clone [repo-url]
cd [repo-folder]
```

### 2. Set up the backend

```bash
cd backend
uv venv
uv pip install -r requirements.txt
```

Create a `.env` file in `backend/`:

```env
GOOGLE_API_KEY=your-api-key
DATABASE_URL=sqlite:///./database.db
```

Do not commit this file, as it contains your API key.

Start the server:

```bash
uv run main.py
```

### 3. Start the frontend

In a second terminal, from the project root:

```bash
cd frontend
npm install
npm run dev
```

Open the URL shown in the terminal (usually `http://localhost:5173`).

## 🔌 API Endpoints

| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| `POST` | `/create` | Create a new story | `StoryJobResponse` |
| `GET`  | `/{job_id}` | Get the details of a generation job | `StoryJobResponse` |
| `GET`  | `/{story_id}/complete` | Get the full story with all nodes and choices | `CompleteStoryResponse` |

You can test the endpoints with Swagger UI at `http://localhost:8000/docs`.

## 🎓 What I Learned

- Setting up separate backend and frontend environments
- Building a small modular application, with each responsibility organized in its own files and folders
- Working with FastAPI and creating routers to connect the frontend to the backend
- Testing and checking my backend with Swagger UI
- Using an external AI service with an API key
- Writing a system prompt to get the content and output format I want from the LLM

## ⚠️ Issues You May Encounter

- **Slow story generation:** creating a story can take a long time. This may be due to the free Gemini API key, or to the amount of text being generated.

## 🤝 Feedback

If you find an issue or have an idea for an improvement, don't hesitate to contact me at [your email or GitHub profile], or open an issue on this repository.

⭐ **If you like this project, don't forget to give this repo a star!**

## 👤 Author

- Abderahmen Abdelmoula 2éme IDSD 2


- 💼 [LinkedIn](https://www.linkedin.com/in/abderahmen-abdelmoula-826256201?utm_source=share_via&utm_content=profile&utm_medium=member_ios)
- 🐙 [GitHub](https://github.com/ZafZ-code)