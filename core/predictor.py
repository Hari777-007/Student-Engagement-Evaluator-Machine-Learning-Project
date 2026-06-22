from utils.model_loader import load_model
from utils.validators import validate_input
from core.feature_builder import build_features
from core.recommender import generate_recommendations

model = load_model()

feature_cols=[
    "total_click",
    "early_clicks",
    "early_active_days",
    "first_activity_day",
    "does_pre_course_did"
]

def predict_recommend(student_dict):
    validate_input(student_dict)

    input_df=build_features(student_dict)

    risk_probability=model.predict_proba(input_df)[0][1]
    if risk_probability>=0.7:
        risk_level="HIGH"

    elif risk_probability>=0.4:
        risk_level="MEDIUM"

    else:
        risk_level="LOW"

    observations,actions=generate_recommendations(risk_probability,input_df.iloc[0].to_dict())
    tree_explanation=explain_tree_decision(model,input_df,feature_cols)

    return {
        "risk_probability": round(float(risk_probability),3),
        "risk_level":risk_level,
        "observations":observations,
        "recommendations":actions,
        "model_explanation":tree_explanation
    }


def explain_tree_decision(model,input_df,feature_names):
    node_indicators=model.decision_path(input_df)
    feature=model.tree_.feature
    threshold=model.tree_.threshold
    #print(node_indicators)
    #print(node_indicators.indices)
    #print(feature)
    #print(threshold)


    explanation=[]
    for node_id in node_indicators.indices:
        if feature[node_id] != -2:
            fname=feature_names[feature[node_id]]
            thresh=threshold[node_id]
            val=input_df.iloc[0][fname]

            if val <= thresh:
                explanation.append(
                    f"{fname.replace('_',' ').title()} <= {int(thresh)}"
                )
            else:
                explanation.append(f"{fname.replace('_',' ' ).title()} > {int(thresh)}")

    return explanation            








