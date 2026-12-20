
# Training tickets for the AI101 ticket triage project

training_tickets = [
    # Billing
    {"text": "My payment failed", "category": "Billing"},
    {"text": "I need a copy of my invoice", "category": "Billing"},
    {"text": "I would like a refund", "category": "Billing"},
    {"text": "My billing information is incorrect", "category": "Billing"},

    # Account Support
    {"text": "I cannot reset my password", "category": "Account Support"},
    {"text": "My login is not working", "category": "Account Support"},
    {"text": "I forgot my password", "category": "Account Support"},
    {"text": "I cannot access my account", "category": "Account Support"},

    # Bug
    {"text": "The app keeps freezing", "category": "Bug"},
    {"text": "The application is crashing", "category": "Bug"},
    {"text": "I keep getting an error", "category": "Bug"},
    {"text": "The website freezes when I open it", "category": "Bug"},

    # Other / Needs Review
    {"text": "What are your store hours?", "category": "Other / Needs Review"},
    {"text": "I have a question about your services", "category": "Other / Needs Review"},
    {"text": "Where can I find more information?", "category": "Other / Needs Review"},
    {"text": "I need help with something else", "category": "Other / Needs Review"},
    
    # Additional training examples
    {"text": "I was charged twice for my subscription", "category": "Billing"},
    {"text": "I cannot sign in after resetting my password", "category": "Account Support"},
    {"text": "The application crashes when I submit a payment", "category": "Bug"},
]

test_tickets = [
    {"text": "My card was charged twice", "category": "Billing"},
    {"text": "I need help signing into my account", "category": "Account Support"},
    {"text": "The mobile app crashes on startup", "category": "Bug"},
    {"text": "I received an invoice for the wrong amount", "category": "Billing"},
    {"text": "I can't log in after changing my password", "category": "Account Support"},
    {"text": "The page keeps freezing when I submit the form", "category": "Bug"},
    {"text": "Can you explain your return policy?", "category": "Other / Needs Review"},
    {"text": "My subscription payment was declined", "category": "Billing"},
]

def load_tickets(split):
    if split == "train":
        return training_tickets

    if split == "test":
        return test_tickets

    raise ValueError(f"Unknown dataset split: {split}")
