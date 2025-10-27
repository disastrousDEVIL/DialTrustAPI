import os
import django
import random
from datetime import timedelta, datetime
from django.utils import timezone

# --- Setup Django environment ---
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
django.setup()

from app.models.user import User
from app.models.interaction import UserInteraction

print("🌱 Seeding realistic interaction data...")

# --- Ensure a broader set of users ---
names = [
    ("Aarav", "9100000001"),
    ("Riya", "9100000002"),
    ("Vikram", "9100000003"),
    ("Neha", "9100000004"),
    ("Kabir", "9100000005"),
    ("Isha", "9100000006"),
]

users = []
for name, phone in names:
    user, _ = User.objects.get_or_create(
        phone_number=phone,
        defaults={"first_name": name, "password": "test123"}
    )
    users.append(user)

types = ["call", "message", "spam_report"]

# --- Clear old data ---
UserInteraction.objects.all().delete()

# --- Create richer metadata pools ---
sample_messages = [
    "Hey, are you free tomorrow?",
    "Let’s meet for lunch!",
    "Don’t forget the documents.",
    "Spam detected from this number.",
    "Missed call alert.",
    "Please call back.",
]

spam_reasons = [
    "Telemarketing call",
    "Lottery scam attempt",
    "Fake insurance agent",
    "Robocall detected",
    "Suspicious payment request",
]

print(f"👥 {len(users)} users loaded.")

# --- Generate interactions for last 10 days ---
now = timezone.now()
for day_offset in range(10):
    date = now - timedelta(days=day_offset)
    for _ in range(random.randint(15, 40)):  # 15–40 per day
        initiator = random.choice(users)
        receiver = random.choice([u for u in users if u != initiator])

        # Weighted probability for interaction types
        interaction_type = random.choices(
            types,
            weights=[0.55, 0.35, 0.10]  # mostly calls and messages, fewer spam
        )[0]

        # Generate realistic metadata
        if interaction_type == "call":
            meta = {
                "duration_sec": random.randint(30, 600),
                "call_quality": random.choice(["good", "average", "poor"]),
                "time_of_day": random.choice(["morning", "afternoon", "evening"]),
            }
        elif interaction_type == "message":
            meta = {
                "content": random.choice(sample_messages),
                "chars": random.randint(20, 140),
            }
        else:  # spam_report
            meta = {
                "reason": random.choice(spam_reasons),
                "reported_from": initiator.first_name,
                "severity": random.choice(["low", "medium", "high"]),
            }

        created_time = date - timedelta(
            minutes=random.randint(0, 1440)
        )  # random time in that day

        UserInteraction.objects.create(
            initiator=initiator,
            receiver=receiver,
            interaction_type=interaction_type,
            metadata=meta,
            created_at=created_time,
        )

print("✅ Done seeding!")
print("📊 Total interactions:", UserInteraction.objects.count())
