from collections import Counter

from tickets import load_tickets
from router import route


def accuracy(predict, tickets):
    total = 0
    correct = 0

    for ticket in tickets:
        predicted = predict(ticket["text"])
        actual = ticket["category"]

        total += 1

        if predicted == actual:
            correct += 1

    if total == 0:
        return 0.0

    return correct / total


def show_mistakes(predict, tickets):
    for ticket in tickets:
        predicted = predict(ticket["text"])
        actual = ticket["category"]

        if predicted != actual:
            print("\nTicket:", ticket["text"])
            print("Expected:", actual)
            print("Predicted:", predicted)


# Load training and test tickets
train_tickets = load_tickets("train")
test_tickets = load_tickets("test")


# Calculate router accuracy
train_accuracy = accuracy(route, train_tickets)
test_accuracy = accuracy(route, test_tickets)


# Display router results
print("Training ticket count:", len(train_tickets))
print("Training accuracy:", f"{train_accuracy:.2%}")

print("\nTest ticket count:", len(test_tickets))
print("Test accuracy:", f"{test_accuracy:.2%}")


# Count training categories
category_counts = Counter(
    ticket["category"] for ticket in train_tickets
)

majority_category = max(category_counts, key=category_counts.get)

print("\nCategory counts:", category_counts)
print("Majority category:", majority_category)


# Majority-category baseline predictor
def baseline_predict(text):
    return majority_category


# Calculate baseline accuracy
baseline_train_accuracy = accuracy(baseline_predict, train_tickets)
baseline_test_accuracy = accuracy(baseline_predict, test_tickets)

print("\nBaseline training accuracy:", f"{baseline_train_accuracy:.2%}")
print("Baseline test accuracy:", f"{baseline_test_accuracy:.2%}")


# Show training mistakes
print("\nTraining mistakes:")
show_mistakes(route, train_tickets)
print("\nTest mistakes:")
show_mistakes(route, test_tickets)