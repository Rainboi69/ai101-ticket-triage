from collections import Counter

from tickets import load_tickets
from router import route


# Load training tickets only
tickets = load_tickets("train")

# Route each ticket and count the resulting categories
coverage = Counter(route(text) for text in tickets)

# Display coverage results
print("Training ticket count:", len(tickets))
print("Coverage:", coverage)
print("Total tickets routed:", sum(coverage.values()))