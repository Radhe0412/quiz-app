import json
with open('ques.json','r') as f:
    ques=json.load(f)
if not ques:
    print("No questions available!")
    exit()
print("WELCOME TO THE QUIZ APP!!")
score=0
tot=len(ques)
for i,q in enumerate(ques,start=1):
    print(f"\nQuestion {i}: {q['q']}")
    ans=input("Your answer:").strip().lower()
    if ans.lower()==q['a'].strip().lower():
        print("Correct answer!")
        score+=1
    else:
        print("Wrong answer!")
        print("Correct answer!:",q['a'])
percentage = (score / tot) * 100

print("\n----- QUIZ RESULT -----")
print("Total Questions:", tot)
print("Correct Answers:", score)
print("Wrong Answers:", tot - score)
print("Percentage:", percentage, "%")
with open("results.txt","a") as f:
    f.write(f"Score:{score},{tot},"f"Percentage:{percentage}")
print("Result saved successfully")