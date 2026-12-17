marks = {"sanket": 90,
         "onkar": 80,
         "prtaik": 70}
# print(marks, type(marks))

print(marks.items()) # getting key-values pairs
print(marks.keys()) # getting keys
print(marks.values()) # getting values

marks.update({"sanket": 45}) # updating the value of sanket
print(marks)
# print(marks["sanket"]) 
