import pandas as pd
import random

# Number of records to generate
num_students = 20  

# Define sample attribute choices
names = ["Aman","Priya","Rahul","Sneha","Kunal","Nisha","Arvind","Simran","Tanmay","Anjali",
         "Deepak","Riya","Sachin","Juhi","Harsh","Muskan","Ashish","Shruti","Rohit","Varsha",
         "Neha","Sourav","Rekha","Tanya","Kiran","Omkar","Dipti","Sunil","Farhan","Shreya"]
surnames = ["Sharma","Das","Roy","Gupta","Jain","Patel","Kumar","Kaur","Mohanty","Singh",
            "Yadav","Chakraborty","Verma","Agarwal","Ali","Pandey","Sen","Sinha","Reddy","Nair"]

departments = ["CSE","IT","ECE","EEE","ME","CE"]
years = [1,2,3,4]
genders = ["M","F"]

data = {
    "student_id": [],
    "name": [],
    "age": [],
    "gender": [],
    "department": [],
    "year": [],
    "cgpa": [],
    "attendance_percentage": [],
    "hosteller": []
}

for i in range(num_students):
    sid = f"S{i+1:03d}"
    fname = random.choice(names)
    lname = random.choice(surnames)
    
    data["student_id"].append(sid)
    data["name"].append(f"{fname} {lname}")
    data["age"].append(random.randint(18,23))
    data["gender"].append(random.choice(genders))
    data["department"].append(random.choice(departments))
    data["year"].append(random.choice(years))
    data["cgpa"].append(round(random.uniform(6.0, 10.0),2))
    data["attendance_percentage"].append(random.randint(65,100))
    data["hosteller"].append(random.randint(0,1))

df = pd.DataFrame(data)
print(df)

# Save to CSV
df.to_csv("students_generated_20.csv", index=False)

print("\nDataset successfully saved as students_generated_20.csv")
