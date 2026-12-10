import pandas as pd

hospital_patient_data ={

    "patient_id" : [101,102,103,104,105,106,107,108,109,110],
    "age" : [22,33,25,26,28,45,16,15,34,39],
    "gender" : ["male","male","female","male","female","female","female","female","male","male"],
    "disease" : ["fever","cough","stomach pain","leg pain","headache","fever","fever","stomach pain","cough","stomach pain"],
    "hospital days" :[12,15,16,18,19,2,5,6,8,7]

}
hp = pd.DataFrame(hospital_patient_data)
print(hp)

# most common disease

maximum_disease = hp["disease"].max()
print(maximum_disease)

# average patient age

average = hp["age"].mean()
print(average)

# maximum hospital stay

maximum = hp["hospital days"].max()
print(maximum)

# gender distribution

count = hp["gender"].count()
print(count)

# disease wise patient count

patient_count = hp["disease"].value_counts()
print(patient_count)

