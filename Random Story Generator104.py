import random

subjects = ["A robot", "A cat", "A student"]
verbs = ["found", "created", "discovered"]
objects = ["a treasure", "a portal", "a secret code"]

story = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

print(story)