

import string


# Define keyword categories
billing_keywords = {
    "payment", "invoice", "refund", "billing", "charged"
}

bug_keywords = {
    "freezing", "freezes", "crashing", "crashes", "error"
}


# Convert text into a set of lowercase words
def words(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return set(text.split())


# Forward-chaining router with rule trace
def route_with_trace(text):
    ticket_words = words(text)
    trace = []

    # Step 1: Derive intermediate facts
    money_related = bool(
        ticket_words & (billing_keywords | {"card", "subscription"})
    )

    technical_problem = bool(
        ticket_words & (bug_keywords | {"crash"})
    )

    # Step 2: Record which fact rules fired
    if money_related:
        trace.append("money_rule")

    if technical_problem:
        trace.append("technical_problem_rule")

    # Step 3: Apply decision rules
    if technical_problem and money_related:
        trace.append("money_and_technical_bug_rule")
        return "Bug", trace

    if money_related:
        trace.append("billing_rule")
        return "Billing", trace

    if ticket_words & {"password", "login", "access", "account"}:
        trace.append("account_support_rule")
        return "Account Support", trace

    if technical_problem:
        trace.append("bug_rule")
        return "Bug", trace

    trace.append("default_rule")
    return "Other / Needs Review", trace


# Standard router interface
def route(text):
    category, trace = route_with_trace(text)
    return category


# Run tests
if __name__ == "__main__":
    print("Route function tests:")
    print(route("My payment failed"))
    print(route("The app keeps freezing"))
    print(route("I have a question about store hours"))
    print(route("I cannot reset my password"))
    print(route("My login is not working"))
    print(route("My password reset has a billing issue"))
    print(route("I was charged twice for my subscription"))
    print(route("The application crashes when I submit a payment"))

    # Test forward-chaining trace
    print("\nForward Chaining Trace:")

    ticket = "The application crashes when I submit a payment"

    category, trace = route_with_trace(ticket)

    print("Ticket:", ticket)
    print("Final category:", category)
    print("Rules fired:", trace)

