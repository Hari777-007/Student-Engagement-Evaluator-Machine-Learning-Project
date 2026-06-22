REQUIRED_FIELDS=[
    "total_click",
    "early_clicks",
    "early_active_days",
    "first_activity_day",
    "does_pre_course_did"
]


def validate_input(student_dict):
    missing=[k for k in REQUIRED_FIELDS if k not in student_dict]
    if missing:
        raise ValueError(f"Missing required fields : {missing}")