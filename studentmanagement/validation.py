def validate_student (student_id, name, age, marks):
    if not student_id:
        return False
    if not name:
        return False
    if age<=0:
        return False
    if marks< 0 or marks>100:
        return False
    return True   