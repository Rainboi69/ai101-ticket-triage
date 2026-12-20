
import string


# Define keyword categories
billing_keywords = {"payment", "invoice", "refund", "billing", "charged"}
bug_keywords = {"freezing", "freezes", "crashing", "crashes", "error"}


# Convert text into a set of lowercase words
def words(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return set(text.split())


# Route tickets to the correct category
def route(text):
    ticket_words = words(text)

    # Account Support: password OR login, but NOT billing
    if (ticket_words & {"password", "login", "access", "account"}) and not (ticket_words & billing_keywords):
        return "Account Support"

    elif ticket_words & billing_keywords:
        return "Billing"

    elif ticket_words & bug_keywords:
        return "Bug"

    else:
        return "Other / Needs Review"


# Run tests
if __name__ == "__main__":
    print("Route function tests:")
    print(route("My payment failed"))
    print(route("The app keeps freezing"))
    print(route("I have a question about store hours"))
    print(route("I cannot reset my password"))
    print(route("My login is not working"))
    print(route("My password reset has a billing issue"))
