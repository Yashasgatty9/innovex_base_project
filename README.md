# Innovex Base Project

An AI-powered ancestral knowledge platform developed as an initial prototype during Innovex. The project explores how artificial intelligence can make traditional knowledge more accessible through conversational interactions, voice input, and AI-generated visual content.

> **Note:** This repository contains the base prototype developed during the initial phase of Innovex. The final MVP was redesigned and developed separately.

## Overview

The project aims to create an interactive platform where users can explore ancestral knowledge through an AI-powered conversational interface. It combines a Python backend, a React frontend, and cloud-based services to support text-based interactions, speech processing, and visual generation.

## Tech Stack

**Frontend**
- React.js
- Vite
- JavaScript
- CSS

**Backend**
- Python
- FastAPI
- REST APIs

**Integrations & Services**
- OpenAI API – AI-powered responses
- Replicate API – AI media generation
- Google Firebase / Firestore – Cloud data storage
- Speech-to-Text processing

## Project Structure

```text
innovex_base_project/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── services/
│       ├── art_service.py
│       ├── avatar_service.py
│       ├── firestore_service.py
│       ├── openai_service.py
│       └── stt_service.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── App.jsx
│   │   ├── api.js
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── .gitignore
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Yashasgatty9/innovex_base_project.git
cd innovex_base_project
```

### 2. Backend Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
cd backend
pip install -r requirements.txt
```

Configure the required API keys and Firebase credentials in a local `.env` file according to the variable names expected by the backend.

Start the backend:

```bash
uvicorn app:app --reload
```

Backend API: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite, usually:

`http://localhost:5173`

## Environment Configuration

The application requires appropriate API credentials and cloud-service configuration.

Keep all credentials in local environment files. Never commit `.env` files, private keys, or service-account JSON files to GitHub.

## Project Status

**Status:** Initial Prototype

This repository represents the foundational implementation and experimentation phase of the Innovex project. The final MVP followed a different implementation and design direction and is maintained separately.

## Acknowledgements

Developed as part of the Innovex project initiative, exploring the intersection of artificial intelligence, conversational systems, and traditional knowledge.
