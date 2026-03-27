medical_cause = input("Did you have a medical cause? (Y/N): ")
if medical_cause == "Y":
    print("Ypu are allowed")
else:
    atten=int(input("Enter the attendencce of the student:"))
    if atten > 75:
        print("Allowed")
    else:
        print("Not allowed")