import uuid

GRAPHS = {}
RUNS = {}

class GraphEngine:
    def __init__(self, nodes, edges, start_node):
        self.nodes = nodes
        self.edges = edges
        self.start_node = start_node

    def run(self, initial_state, tools):
        run_id = str(uuid.uuid4())
        state = initial_state.copy()
        log = []
        current = self.start_node

        while current:
            func_name = self.nodes[current]
            func = tools[func_name]

            output = func(state)
            state.update(output)
            log.append({"node": current, "output": output})

            next_step = self.edges.get(current)

            if isinstance(next_step, dict):
                condition = next_step["condition"]
                if eval(condition, {}, {"state": state}):
                    current = next_step["true"]
                else:
                    current = next_step["false"]
            else:
                current = next_step

        RUNS[run_id] = {"state": state, "log": log}
        return run_id, state, log
