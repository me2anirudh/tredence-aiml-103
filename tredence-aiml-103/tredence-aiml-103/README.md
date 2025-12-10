# Tredence AIML Assignment - Workflow Engine

A minimal workflow engine built using FastAPI.

## Features
- Node-based execution
- Shared state passing
- Branching
- Looping
- In-memory graph and run storage
- Example workflow: Code Review Mini-Agent

## How to Run
```
uvicorn main:app --reload
```

## API Endpoints
### POST /graph/create
### POST /graph/run
### GET /graph/state/{run_id}
### GET /graph/example
