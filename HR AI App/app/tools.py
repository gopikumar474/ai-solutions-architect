def get_leave_balance(employee_id: str):

    return {
        "employee_id": employee_id,
        "leave_balance": 18
    }


def search_policy(topic: str):

    policies = {
        "leave": {
            "summary": (
                "Employees may carry forward a maximum of "
                "15 leave days to the next calendar year."
            ),
            "max_carry_forward_days": 15
        }
    }

    return policies.get(topic, "Policy not found")

def create_jira_ticket(reason: str):
    return {
        "ticket_id": "HR-1001",
        "status": "CREATED",
        "reason": reason
    }