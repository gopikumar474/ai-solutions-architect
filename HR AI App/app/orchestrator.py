from app.tools import (
    get_leave_balance,
    search_policy,
    create_jira_ticket
)


def determine_tool(question: str):

    q = question.lower()

    if "balance" in q or "leave" in q:
        return "leave_balance"

    if "policy" in q or "carry forward" in q:
        return "policy"

    if "carry forward" in q:
        return "carry_forward"

    if "create ticket" in q or "raise ticket" in q:
        return "create_ticket"

    return "general"

def execute(question: str):

    tool = determine_tool(question)

    if tool == "leave_balance":
        return get_leave_balance("EMP001")

    if tool == "policy":
        return search_policy("leave")

    if tool == "carry_forward":

        balance = get_leave_balance("EMP001")

        policy = search_policy("leave")

        return {
            "leave_balance": balance,
            "policy": policy
        }

    if tool == "create_ticket":
        return create_jira_ticket("Issue with leave balance")

    return {
        "message": "No tool selected"
    }