from pydantic import BaseModel

class GraphCreateRequest(BaseModel):
    nodes: dict
    edges: dict
    start_node: str

class RunRequest(BaseModel):
    graph_id: str
    initial_state: dict
