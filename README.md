# Brew Journal

![badge0](https://img.shields.io/badge/Next.js-14-000000?logo=nextdotjs&logoColor=white) ![badge1](https://img.shields.io/badge/React-18-61dafb?logo=react&logoColor=white) ![badge2](https://img.shields.io/badge/TypeScript-5-3178c6?logo=typescript&logoColor=white) ![badge3](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white) ![badge4](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

Coffee brewing journal — recipes by method (V60, AeroPress, espresso), water/coffee ratios, grind size, taste notes, rating per brew, brand inventory.

## Architecture

This is a fullstack monorepo:

- **`frontend/`** — Next.js + Zustand (TypeScript)
- **`backend/`** — Python + FastAPI

Each side has its own README inside its folder with stack-specific instructions.

## Quick start

```bash
# 1. Start the API
cd backend
pip install -r requirements.txt && uvicorn app.main:app --reload

# 2. In a second terminal, start the web app
cd frontend
npm install && npm run dev
```

The frontend expects the backend to be running on its default port. Adjust `VITE_API_URL` (or the equivalent env variable in `frontend/`) if you change it.

## Project structure

```
brew-journal-app/
├── backend/         # Python + FastAPI
├── frontend/        # Next.js + Zustand (TypeScript)
└── README.md        # this file
```

## License

MIT

## Author

Built by [@Edx0n](https://github.com/Edx0n)
