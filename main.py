#input student details
name = input("Enter your name: ")
age = int(input("Enter your age: "))
exam_score = int(input("Enter your exam score: "))
assessment_score = int(input("Enter your assessment score: "))
fees = int(input("Enter your fees paid: "))

total = exam_score + assessment_score

print("\n---STUDENT REPORT---")
print("Name:",name)
print("Exam Score:",exam_score)
print("Assessment Score:",assessment_score)
print("Total Score:",total)
print("Fees Paid:",fees)

# Check pass or fail for each component
if exam_score >= 25:
    exam_status = "Passes"
else:
    exam_status = "Failed"

if assessment_score >= 15:
    assessment_status = "Passed"
else:
    assessment_status = "Failed"

print("\nComponent Results:")
print("Exam:", exam_status)
print("Assessment:", assessment_status)

#required
requirement1= (exam_score >=25 and
            assessment_score >=15)
#required
requirement2= (total == 39 and
               ((exam_score >= 25 and
assessment_score >= 14) or
                (exam_score >= 24 and
assessment_score >= 15)))

#certificate
if (requirement1 and requirement2) and fees >= 100:
    print("\nSTATUS;PASSED")
    print("CERTIFICATE: ISSUED")

elif (requirement1 and requirement2) and fees < 100:
    print("\nSTATUS: PASSED BUT")
    print("CERTIFICATE: NOT ISSUED (fees not fully paid)")

else:
    print("\nSTATUS: FAILED")
    print("CERTIFICATE: NOT ISSUED")

#repeating the rule
if exam_score < 25 and assessment_score < 15:
    print("REMARK: REPEAT (Failed both components)")
    