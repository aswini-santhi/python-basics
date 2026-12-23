students = {"Arun":85,
             "Bala":95, 
             "Ravi":75, 
             "Priya":90,
             "Anu":80
}

topper = "Arun"

for name in students:
    if students[name] > students[topper]:
        topper = name

print("Topper:", topper)
print("Marks:", students[topper])