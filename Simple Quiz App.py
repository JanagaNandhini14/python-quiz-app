# Quiz questions stored in a dictionary
questions = {
    "What is the capital of France? ": "Paris",
    "Which language is used for AI? ": "Python",
    "Who developed the C language? ": "Dennis Ritchie"
}

score = 0

for q, ans in questions.items():
    user_ans = input(q)
    if user_ans.strip().lower() == ans.lower():
        print("✅ Correct!")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is {ans}")

print(f"\n🎉 Your final score: {score}/{len(questions)}")
24