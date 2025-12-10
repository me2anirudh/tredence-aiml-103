EXAMPLE_WORKFLOW = {
    "nodes": {
        "extract": "extract_functions",
        "complexity": "check_complexity",
        "issues": "detect_issues",
        "improve": "suggest_improvements"
    },
    "edges": {
        "extract": "complexity",
        "complexity": "issues",
        "issues": "improve",
        "improve": {
            "condition": "state['quality_score'] >= 70",
            "true": None,
            "false": "issues"
        }
    },
    "start_node": "extract"
}
