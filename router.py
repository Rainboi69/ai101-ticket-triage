
import string


# Define keyword categories
billing_keywords = {"payment", "invoice", "refund", "billing"}
bug_keywords = {"freezing", "freezes", "crashing", "error"}


# Convert text into a set of lowercase words
def words(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return set(text.split())


# Original router
def route(text):
    ticket_words = words(text)

    # Step 1: Create intermediate facts
    technical_problem = bool(
        ticket_words & (bug_keywords | {"crash", "crashes"})
    )

    money_related = bool(
        ticket_words & (billing_keywords | {"card", "charged", "subscription"})
    )

    # Step 2: Apply rules using the intermediate facts
    if technical_problem and money_related:
        return "Bug"

    if money_related:
        return "Billing"

    # Existing category rules
    if ticket_words & {"password", "login", "access"}:
        return "Account Support"

    elif ticket_words & bug_keywords:
        return "Bug"

    else:
        return "Other / Needs Review"


# New router that records which rules fired
def route_with_trace(text):
    ticket_words = words(text)
    trace = []

    # Step 1: Derive intermediate facts
    money_related = bool(
        ticket_words & (billing_keywords | {"card", "charged", "subscription"})
    )

    technical_problem = bool(
        ticket_words & (bug_keywords | {"crash", "crashes"})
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

    if ticket_words & {"password", "login", "access"}:
        trace.append("account_support_rule")
        return "Account Support", trace

    if ticket_words & bug_keywords:
        trace.append("bug_rule")
        return "Bug", trace

    trace.append("default_rule")
    return "Other / Needs Review", trace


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
