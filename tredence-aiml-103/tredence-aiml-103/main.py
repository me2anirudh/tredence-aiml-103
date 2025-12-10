from fastapi import FastAPI
from engine import GraphEngine, GRAPHS, RUNS
from models import GraphCreateRequest, RunRequest
from tools import TOOLS
from workflows import EXAMPLE_WORKFLOW
import uuid

app = FastAPI()

@app.post("/graph/create")
def create_graph(request: GraphCreateRequest):
    graph_id = str(uuid.uuid4())
    GRAPHS[graph_id] = GraphEngine(
        request.nodes, request.edges, request.start_node
    )
    return {"graph_id": graph_id}

@app.post("/graph/run")
def run_graph(req: RunRequest):
    graph = GRAPHS[req.graph_id]
    run_id, final_state, log = graph.run(req.initial_state, TOOLS)
    return {"run_id": run_id, "final_state": final_state, "log": log}

@app.get("/graph/state/{run_id}")
def get_state(run_id: str):
    return RUNS.get(run_id, {"error": "Run not found"})

@app.get("/graph/example")
def create_example_graph():
    graph_id = str(uuid.uuid4())
    wf = EXAMPLE_WORKFLOW
    GRAPHS[graph_id] = GraphEngine(wf["nodes"], wf["edges"], wf["start_node"])
    return {"graph_id": graph_id}
