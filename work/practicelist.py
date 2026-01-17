subjects = ["Math", "Science", "English", "History", "Computer Science"]

for subject in subjects:
    print(subject)


# Add a new subject in the middle
subjects.insert(2, "Art")   # inserts at index 2

# Remove one subject
subjects.remove("History")


#sort the list alphabetically
subjects.sort()
print(subjects)


# Print the updated list
for subject in subjects:
    print(subject)
