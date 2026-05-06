def get_learning_module(category):
    """
    Return instructional troubleshooting guide
    based on complaint category.
    """

    modules = {

        "Technical Issue": {
            "title": "🔧 Troubleshooting Login & Technical Issues",

            "objective": (
                "Help users resolve common account access "
                "and technical problems."
            ),

            "steps": [
                "Reset your password using the account recovery page.",
                "Clear browser cache and cookies.",
                "Try logging in using another browser or device.",
                "Ensure two-factor authentication is working correctly.",
                "Contact technical support if the issue persists."
            ]
        },

        "Billing": {
            "title": "💳 Resolving Billing Problems",

            "objective": (
                "Help users understand and resolve payment "
                "or billing issues."
            ),

            "steps": [
                "Review recent transactions in billing history.",
                "Verify your payment method is active.",
                "Check for duplicate charges.",
                "Update expired card information.",
                "Contact billing support for unresolved charges."
            ]
        },

        "Refund": {
            "title": "💸 Refund Request Guidance",

            "objective": (
                "Guide users through refund request and tracking."
            ),

            "steps": [
                "Confirm the refund request was submitted.",
                "Check refund processing timelines.",
                "Monitor your bank account for updates.",
                "Verify original payment method details.",
                "Contact support if refund exceeds expected timeframe."
            ]
        },

        "Complaint": {
            "title": "📞 Customer Support Escalation Guide",

            "objective": (
                "Help users escalate unresolved service concerns."
            ),

            "steps": [
                "Collect previous ticket or case numbers.",
                "Document unresolved issues clearly.",
                "Request escalation to senior support.",
                "Monitor support email for updates.",
                "Provide feedback after issue resolution."
            ]
        }
    }

    return modules.get(
        category,
        {
            "title": "General Support Guide",
            "objective": "Assist customer with issue resolution.",
            "steps": [
                "Contact customer support for assistance."
            ]
        }
    )


# 🔹 Test block
if __name__ == "__main__":

    module = get_learning_module("Technical Issue")

    print("\n🎓 Learning Module\n")

    print("Title:", module["title"])
    print("Objective:", module["objective"])

    print("\nSteps:")

    for step in module["steps"]:
        print("-", step)