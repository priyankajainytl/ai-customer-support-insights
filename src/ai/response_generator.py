def generate_response(category, sentiment):
    if category == "Billing":
        return "We apologize for the billing issue. Please check your transaction history or contact support for assistance."

    elif category == "Technical Issue":
        return "We understand you're facing a technical issue. Please try restarting the application or resetting your credentials."

    elif category == "Refund":
        return "Your refund request is being processed. Please allow 5–7 business days for completion."

    elif category == "Complaint":
        return "We’re sorry for the inconvenience. Our team is reviewing your concern and will resolve it जल्द."

    else:
        return "Thank you for reaching out. Our team will assist you shortly."


if __name__ == "__main__":
    print(generate_response("Billing", "Negative"))