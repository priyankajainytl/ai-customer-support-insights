def get_learning_module(category):
    modules = {
        "Billing": [
            "Check your billing statement for duplicate charges",
            "Verify recent transactions",
            "Contact support with transaction ID"
        ],
        "Technical Issue": [
            "Restart the application",
            "Clear browser cache",
            "Reset your password",
            "Try using a different browser"
        ],
        "Refund": [
            "Check refund eligibility",
            "Submit refund request",
            "Track refund status"
        ],
        "Complaint": [
            "Document the issue clearly",
            "Contact support with details",
            "Follow up if unresolved"
        ]
    }

    return modules.get(category, ["Follow standard troubleshooting steps"])


if __name__ == "__main__":
    print(get_learning_module("Technical Issue"))