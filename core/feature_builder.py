import pandas as pd

def build_features(student_dict):
    df= pd.DataFrame([student_dict])
    features=[
    "total_click",
    "early_clicks",
    "early_active_days",
    "first_activity_day",
    "does_pre_course_did"]

    df["first_activity_day"]=df["first_activity_day"].fillna(999)

    df=df[features].fillna(0)

    return df 