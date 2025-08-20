student ={
    "name":"abdikani",
    "age":20,
    "class":"10th",
    "marks":{
        "math":90,
        "science":85,
        "english":88
    }
}
print(student)
print(sum(student["marks"].values()))

totalmarks=sum(student["marks"].values()
)
average=totalmarks/len(student["marks"])
print(average)