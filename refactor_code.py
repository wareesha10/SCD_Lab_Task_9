def Name(name):
    return name

def Total(marks1, marks2, marks3):
    total = marks1 + marks2 + marks3
    return total

def Average(marks1, marks2, marks3):
    avg = (marks1 + marks2 + marks3) / 3
    return avg
   
def Grade(name, marks1, marks2, marks3):
    total = Total(marks1, marks2, marks3)
    avg = Average(marks1, marks2, marks3)
    
    if avg >= 80:
        g = "A"
    elif avg >= 70:
        g = "B"
    elif avg >= 60:
        g = "C"
    else:
        g = "F"
    print("Name:", name)
    print("Total:", total)
    print("Average:", avg)
    print("Grade:", g)

Grade("Ali", 80, 70, 90)
