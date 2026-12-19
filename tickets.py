# Training tickets for the AI101 ticket triage project

training_tickets = [
    # Billing
    "My payment failed",
    "I need a copy of my invoice",
    "I would like a refund",
    "My billing information is incorrect",

    # Account Support
    "I cannot reset my password",
    "My login is not working",
    "I forgot my password",
    "I cannot access my account",

    # Bug
    "The app keeps freezing",
    "The application is crashing",
    "I keep getting an error",
    "The website freezes when I open it",

    # Other / Needs Review
    "What are your store hours?",
    "I have a question about your services",
    "Where can I find more information?",
    "I need help with something else",
]


def load_tickets(split):
    if split == "train":
        return training_tickets

    raise ValueError(f"Unknown dataset split: {split}")