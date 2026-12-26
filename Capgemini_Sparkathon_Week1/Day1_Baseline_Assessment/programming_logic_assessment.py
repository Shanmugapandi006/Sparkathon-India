"""Day 1: self-assessment of programming and problem-solving foundations."""

print("=" * 56)
print("CAPGEMINI SPARKATHON - WEEK 1 BASELINE")
print("=" * 56)

student = input("Student name: ").strip()
register_no = input("Register number: ").strip()

questions = [
    "Can you read and write a basic Python program?",
    "Can you use if/elif/else to make a decision?",
    "Can you use for and while loops?",
    "Can you break a problem into smaller steps?",
    "Can you identify and fix a simple coding error?"
]

print("\nChoose one response for each statement:")
print("1 - Need to learn | 2 - Practising | 3 - Comfortable")
responses = []

for question in questions:
    while True:
        answer = input(f"\n{question} (1/2/3): ").strip()
        if answer in {"1", "2", "3"}:
            responses.append(answer)
            break
        print("Please enter 1, 2 or 3.")

labels = {"1": "Need to learn", "2": "Practising", "3": "Comfortable"}
print("\nBASELINE SUMMARY")
print("Student:", student)
print("Register number:", register_no)
for index, (question, answer) in enumerate(zip(questions, responses), 1):
    print(f"{index}. {question} - {labels[answer]}")

print("\nUse these actual responses to update baseline_results.md.")
