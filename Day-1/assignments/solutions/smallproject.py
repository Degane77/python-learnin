user ={
    "name":"abdikani",
    "age":20,
    "marks":{
        "math":100,
        "science":51,
        "english":90
    }
}
print (user)

totalmarks = sum(user["marks"].values())
average = totalmarks / len(user["marks"])
print(average,totalmarks)

if average >= 90:
    print("A")
elif average >= 80:
    print("B")
elif average >= 70:
    print("C")
elif average >= 60:
    print("D")
elif average < 60:
    print("F")
