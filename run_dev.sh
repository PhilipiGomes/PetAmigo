#!/bin/bash
export DATABASE_URL=sqlite:///./petamigo.db
export SECRET_KEY=devsecret
uvicorn backend.app.main:app --reload --port 8000
