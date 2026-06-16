import json
students =[ 
    {
    'name':'Aarav',
    'age':21,
    'city':'Mumbai',
    'course':'Science',
    'marks' :56

},
  {
    'name':'Varun',
    'age':19,
    'city':'Bhopal',
    'course':'Maths',
    'marks' :78

},
  {
    'name':'Priya',
    'age':20,
    'city':'Pune',
    'course':'Biology',
    'marks' :69

},
  {
    'name':'Rahul',
    'age':22,
    'city':'Nagpur',
    'course':'physics',
    'marks' :89

}

]


with open('students.json','w') as fs :
    json.dump(students,fs,indent=4)

with open('students.json','r') as fs :
    data = json.load(fs)

count = 0
for i in data:
    if i['marks'] >70:
        print(f"{i['name']} got {i['marks']}")
        count += 1

    else:
        print("Students got less marks then 70..")
        count +=1

print(f"Total students are {count}")