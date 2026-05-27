gpa = 3.7
attendance = 92
sat_score = 1450
has_disciplinary_record = False

good_academics = (gpa >= 3.5) and (attendance >= 90)

academically_qualified = good_academics or (sat_score == 1600)

has_clean_record = not has_disciplinary_record


if academically_qualified and has_clean_record:
    print("Congratulations! You are eligible for the scholarship.")
else:
    print("Sorry, you do not meet the eligibility criteria at this time.")