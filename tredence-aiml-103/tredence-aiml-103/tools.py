def extract_functions(state):
    code = state["code"]
    state["functions"] = code.count("def")
    return {"msg": "functions extracted"}

def check_complexity(state):
    complexity = state["functions"] * 2
    return {"complexity": complexity}

def detect_issues(state):
    issues = max(0, 5 - state["complexity"])
    return {"issues": issues}

def suggest_improvements(state):
    quality = 100 - (state["issues"] * 10)
    return {"quality_score": quality}

TOOLS = {
    "extract_functions": extract_functions,
    "check_complexity": check_complexity,
    "detect_issues": detect_issues,
    "suggest_improvements": suggest_improvements
}
