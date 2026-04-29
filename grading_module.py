def passed_component(score, passing_score):
    """
    Return True if score passes the component, False otherwise.
    """
    return score >= passing_score


def check_requirements(exam_score, assessment_score):
    """
    Check if student satisfies:
    - Requirement 1: exam >= 25 and assessment >= 15
    - Requirement 2: condoned case, total 39 with exactly one passing component
    Returns:
        meets_req1 (bool), meets_req2 (bool), total_score (int)
    """
    total_score = exam_score + assessment_score

    meets_req1 = passed_component(exam_score, 25) and passed_component(assessment_score, 15)
    
    is_exam_pass = passed_component(exam_score, 25)
    is_assessment_pass = passed_component(assessment_score, 15)
    meets_req2 = (total_score == 39) and (is_exam_pass != is_assessment_pass)

    return meets_req1, meets_req2, total_score


def get_component_results(exam_score, assessment_score):
    """
    Returns tuple of pass/fail (str) for exam and assessment.
    """
    exam_result = "passed" if passed_component(exam_score, 25) else "failed"
    assessment_result = "passed" if passed_component(assessment_score, 15) else "failed"
    return exam_result, assessment_result


def final_decision(meets_req1, meets_req2, fees_paid, exam_pass, assessment_pass):
    """
    Return final student status string.
    """
    fees_full = fees_paid >= 100

    if (meets_req1 or meets_req2) and fees_full:
        return "Certificate Issued. Congratulations!"
    if not meets_req1 and not meets_req2:
        if not exam_pass and not assessment_pass:
            return "Failed both components - You will be repeated."
        else:
            return "Failed the course."
    if (meets_req1 or meets_req2) and not fees_full:
        return "Passed requirements but fees not paid in full. Certificate not issued."
    return "Failed the course."