import json
import os

FILE_NAME = "topics.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        topics = json.load(file)
else:
    topics = []

flag = True

while flag == True:
    print("\nWhat would you like to do?")
    print("1. Add a topic")
    print("2. View Revision Schedule (Weakest First)")
    print("3. Update Confidence Level")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        subject = input("Enter subject (e.g., Physics, Maths): ")
        topic = input("Enter a topic: ")
        confidence = int(input("Enter confidence level (1-5): "))

        entry = {
            "subject": subject,
            "topic": topic,
            "confidence": confidence
        }

        topics.append(entry)
        with open(FILE_NAME, "w") as file:
            json.dump(topics, file, indent=4)

        print("Topic saved to file!")

    elif choice == "2":
        if len(topics) == 0:
            print("No topics added")
        else:
            # Sort from lowest confidence (1) to highest (5)
            sorted_topics = sorted(topics, key=lambda item: item["confidence"])

            print("\n--- Priority Revision Schedule ---")
            for idx, item in enumerate(sorted_topics, start=1):
                print(f"{idx}. [{item['subject']}] {item['topic']} - Confidence: {item['confidence']}/5")

    elif choice == "3":
        if len(topics) == 0:
            print("No topics to update.")
        else:
            for idx, item in enumerate(topics, start=1):
                print(f"{idx}. [{item['subject']}] {item['topic']} (Current: {item['confidence']}/5)")

            num = int(input("Enter topic number to update: ")) - 1
            if 0 <= num < len(topics):
                new_conf = int(input("Enter new confidence level (1-5): "))
                topics[num]["confidence"] = new_conf

                with open(FILE_NAME, "w") as file:
                    json.dump(topics, file, indent=4)
                print("Confidence updated!")
            else:
                print("Invalid topic number.")

    elif choice == "4":
        print("Exiting the program")
        flag = False
    else:
        print("Invalid choice")
