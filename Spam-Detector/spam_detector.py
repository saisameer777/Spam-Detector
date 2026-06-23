spam_words = ["win", "free", "offer", "money"]

message = input("Enter Message: ").lower()

for word in spam_words:
    if word in message:
        print("Spam Detected")
        break
else:
    print("Not Spam")
