def predict_student():
    print("\nEnter Student Details:")

    study_hours = float(input("Study Hours: "))
    attendance = float(input("Attendance (%): "))
    internal_marks = float(input("Internal Marks: "))
    sleep_hours = float(input("Sleep Hours: "))
    prev_score = float(input("Previous Score: "))

    print("\nParental Education Options: Low / Medium / High")
    parent_edu_input = input("Enter Parental Education: ")

    print("\nInternet Access Options: Yes / No")
    internet_input = input("Enter Internet Access: ")

    print("\nExtra Activities Options: Yes / No")
    extra_input = input("Enter Extra Activities: ")

    # Convert using encoders
    parent_edu = encoders["Parental_Education"].transform([parent_edu_input])[0]
    internet = encoders["Internet_Access"].transform([internet_input])[0]
    extra = encoders["Extra_Activities"].transform([extra_input])[0]

    # Prepare data
    new_data = [[study_hours, attendance, internal_marks,
                 sleep_hours, prev_score, parent_edu,
                 internet, extra]]

    # Scale
    new_data = scaler.transform(new_data)

    # Predict
    prediction = best_model.predict(new_data)

    # Output
    if prediction[0] == 1:
        print("\n🎉 Result: PASS")
    else:
        print("\n❌ Result: FAIL")