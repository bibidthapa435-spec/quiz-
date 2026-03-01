print("welcome to the quiz game")
playing=input("Do you want to play ? ")
if playing.upper()=="YES":
    print("let's start")
else :
    quit()
score=0
answer=input("what is cpu stand for? ")
if answer.lower()=="central processing unit":
    print("correct !")
    score=score+1
else:
    print("incorrect!")
answer=input("what is GPU stand for? ")
if answer.lower()=="graphic processing unit":
    print("correct !")
    score=score+1
else:
    print("incorrect!")

print("total score is ",score)
print("total score is ",(score/2)*100)