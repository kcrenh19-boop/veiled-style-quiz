import csv

def question1():
    print("Q1 — Vibe")
    print("How do you want to feel in your outfit?")
    print("A) Chic")
    print("B) Edgy and dark")
    print("C) Bold")
    print("D) Playfully unexpected")


    print('''Q1 - Vibe
        a
        b
        c
        d'''
          )
    
    first = {
        "A": "dresses with effortless elegance",
        "B": "dresses with a dark cool energy",
        "C": "dresses with that it-girl energy",
        "D": "dresses with sweet unexpected details"
    }
    
    answer = input("Your answer: ")
    answer2=answer.upper()
    if answer2 in first:
        return first[answer2]
    else:
        print("Please enter A, B, C or D")
        return question1()  

def question2():
    print("Q2 — Colour")
    print("What colours do you usually prefer?")
    print("A) Bright colours")
    print("B) Cool tones")
    print("C) Cool with a pop of bright")
    print("D) Neutrals and earth tones")
    
    first = {
        "A": "drawn to colour as expression",
        "B": "lives in a cool curated palette",
        "C": "grounds looks in cool tones with one hit of colour",
        "D": "keeps it rooted in warm understated tones"
    }
    
    answer = input("Your answer: ")
    answer2=answer.upper()
    if answer2 in first:
        return first[answer2]
    else:
        print("Please enter A, B, C or D")
        return question2() 
    
def question3():
    print("Q3 — Prints")
    print("Prints or not?")
    print("A) Bold prints, the louder the better")
    print("B) Subtle textures and tone on tone")
    print("C) One print, everything else clean")
    print("D) No prints, ever")
    
    first = {
        "A": "lets prints do all the talking",
        "B": "finds interest in texture over pattern",
        "C": "uses print as a single focal point",
        "D": "keeps every piece clean and uninterrupted"
    }
    
    answer = input("Your answer: ")
    answer2=answer.upper()
    if answer2 in first:
        return first[answer2]
    else:
        print("Please enter A, B, C or D")
        return question3() 
    
def question4():
    print("Q4 — What will you NEVER wear?")
    print("Enter all that apply, separated by commas")
    print("1) Shorts")
    print("2) Maxi skirts")
    print("3) Midi skirts")
    print("4) Mini skirts")
    print("5) Long pants")
    print("6) Dresses")
    print("7) Sleeveless tops")
    print("8) Tube tops")
    print("9) Long sleeves")
    print("10) Crop tops")
    print("11) Oversized everything")
    print("12) Bodycon")
    
    first = {
    "1": "Shorts",
    "2": "Maxi skirts",
    "3": "Midi skirts",
    "4": "Mini skirts",
    "5": "Long pants",
    "6": "Dresses",
    "7": "Sleeveless tops",
    "8": "Tube tops",
    "9": "Long sleeves",
    "10": "Crop tops",
    "11": "Oversized everything",
    "12": "Bodycon"
    }
    
    answer = input("Your answer: ")
    answer2=answer.upper()
    edited=answer2.split(",")
    final=[]
    for i in edited:
        if i in edited:
            final.append(first[i])
            final2=", ".join(final)
        else:
            print("Please enter 1,2,3,4,5,6,7,8,9,10,11, or 12")
            return question4() 
    return(final2)


def question5():
    print("Q5 — Signature")
    print("Focus of your outfit?")
    print("A) A statement clothing piece")
    print("B) A bag that makes the whole look")
    print("C) Shoes that do the talking")
    print("D) Jewellery as the detail")
    print("E) A great outer layer")
    
    first = {
        "A": "the outfit anchors around one extraordinary piece",
        "B": "a considered bag ties everything together",
        "C": "the shoes are always the punctuation mark",
        "D": "jewellery is where the personality lives",
        "E": "the outer layer is never an afterthought"
    }
    answer = input("Your answer: ")
    answer2=answer.upper()
    if answer2 in first:
        return first[answer2]
    else:
        print("Please enter A, B, C or D")
        return question5() 
    

vibe = question1()
colour = question2()
prints = question3()
never = question4()
signature = question5()

description = f"You are someone who {vibe}, {colour}, and {prints}. Above all, {signature}."
with open('style_data.csv', 'a', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([vibe, colour, prints, signature, never, description])

print(description)
print(f"Never wearing: {never}")


