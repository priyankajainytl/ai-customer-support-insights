
from src.instructional.modules import get_learning_module


def recommend_solution(category, sentiment):
    steps = get_learning_module(category)

    if sentiment == "Negative":
        priority = "High Priority - Immediate Attention Required"
    else:
        priority = "Standard Support"

    return {
        "priority": priority,
        "steps": steps
    }


if __name__ == "__main__":
    print(recommend_solution("Billing", "Negative"))