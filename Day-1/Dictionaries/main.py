# Dictionaries

student={
    "name":"abdikani",
    "age":20,
    "is_student":True
}
print(student)


# accesing items

print(student["name"])
print(student["age"])
print(student["is_student"])

# add item

student["grade"]="A"

print(student)
                        #    Data types


print(type(student))


                    # Remove items using pop

print(student.pop("age"))
print(student)

                    #remove last item using popitem
print(student.popitem())