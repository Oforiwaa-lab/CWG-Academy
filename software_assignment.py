# List of male and female students
males = ["Raphael", "Daniel", "Livingston", "Harrison", "Gideon", "Marcus"]
females = ["Priscilla", "Angela", "Ellis", "Josephine", "Elsie", "Jayda"]

#function for returning males
def get_males():
    return males
#function for returning males
def get_females():
    return females

while True:
    choice = input("Enter 'males' to see male students or 'females' to see female students (or 'exit' to quit): ").lower()
    
    if choice == 'males':
        print("Male Students:", get_males())
    elif choice == 'females':
        print("Female Students:", get_females())
    elif choice == 'exit':
        break
    else:
        print("Invalid input! Please enter either 'males' or 'females' or 'exit' to quit")
