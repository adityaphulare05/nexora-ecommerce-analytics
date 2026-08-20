import os
import joblib
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix

def run_churn_ml_pipeline():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    models_dir = os.path.join(base_dir, "models")
    os.makedirs(models_dir, exist_ok=True)
    
    print("Executing Nexora Machine Learning Churn Prediction Engine...")

    # Load enriched customer dataset
    df = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))

    # Phase 11: Explicit Behavioral Churn Definition
    # Target: churn = 1 if days_since_last_order > 90 days, else 0
    df["churn"] = np.where(df["days_since_last_order"] > 90, 1, 0)
    
    churn_rate = df["churn"].mean()
    print(f"Overall Behavioral Churn Rate (>90 days inactivity): {churn_rate:.2%} ({df['churn'].sum():,} / {len(df):,} customers)")

    # Select Feature Columns
    numeric_features = [
        "age", "order_frequency", "customer_revenue", "customer_profit",
        "average_order_value", "profit_margin", "return_rate",
        "category_count", "average_days_between_orders", "customer_tenure_days"
    ]
    categorical_features = ["gender", "region", "acquisition_channel", "customer_type"]

    X = df[numeric_features + categorical_features]
    y = df["churn"]

    # Train / Test Split (80/20 stratified split)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)

    # Preprocessing Pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_features),
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore"), categorical_features)
        ]
    )

    # Candidate Models
    candidate_models = {
        "Logistic Regression": LogisticRegression(random_state=42, max_iter=1000),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10),
        "Gradient Boosting": GradientBoostingClassifier(n_estimators=100, random_state=42, learning_rate=0.1)
    }

    model_results = []
    trained_pipelines = {}

    for name, clf in candidate_models.items():
        pipe = Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", clf)
        ])
        
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        y_proba = pipe.predict_proba(X_test)[:, 1] if hasattr(pipe, "predict_proba") else y_pred

        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        auc = roc_auc_score(y_test, y_proba)
        cm = confusion_matrix(y_test, y_pred)

        model_results.append({
            "model": name,
            "accuracy": round(acc, 4),
            "precision": round(prec, 4),
            "recall": round(rec, 4),
            "f1_score": round(f1, 4),
            "roc_auc": round(auc, 4),
            "tn": cm[0, 0],
            "fp": cm[0, 1],
            "fn": cm[1, 0],
            "tp": cm[1, 1]
        })
        trained_pipelines[name] = pipe

    df_results = pd.DataFrame(model_results).sort_values(by="roc_auc", ascending=False)
    print("\n--- MODEL EVALUATION COMPARISON ---")
    print(df_results[["model", "accuracy", "precision", "recall", "f1_score", "roc_auc"]].to_string(index=False))

    # Select Best Model based on ROC-AUC & Recall (Business trade-off: Catching churners is primary goal)
    best_model_name = df_results.iloc[0]["model"]
    best_pipeline = trained_pipelines[best_model_name]
    print(f"\nSelected Best Production Model: {best_model_name}")

    # Export best model
    joblib.dump(best_pipeline, os.path.join(models_dir, "best_churn_model.joblib"))
    df_results.to_csv(os.path.join(processed_dir, "churn_model_metrics.csv"), index=False)

    # Phase 13: Feature Importance Explainability
    if best_model_name in ["Random Forest", "Gradient Boosting"]:
        feature_names = numeric_features + list(best_pipeline.named_steps["preprocessor"].named_transformers_["cat"].get_feature_names_out(categorical_features))
        importances = best_pipeline.named_steps["classifier"].feature_importances_
        df_imp = pd.DataFrame({"feature": feature_names, "importance": importances}).sort_values(by="importance", ascending=False)
        
        df_imp.to_csv(os.path.join(models_dir, "churn_feature_importance.csv"), index=False)
        print("\n--- TOP 10 CHURN DRIVERS (FEATURE IMPORTANCE) ---")
        print(df_imp.head(10).to_string(index=False))

    # Score full dataset with churn probabilities & predicted risk class
    df["churn_probability"] = best_pipeline.predict_proba(X)[:, 1].round(4)
    df["predicted_churn_risk"] = pd.cut(df["churn_probability"], bins=[-0.01, 0.35, 0.65, 1.0], labels=["Low Risk", "Medium Risk", "High Risk"])
    
    df.to_csv(os.path.join(processed_dir, "customer_churn_predictions.csv"), index=False)
    print("\nFull customer dataset scored with predicted churn probabilities!")
    
    return df_results

if __name__ == "__main__":
    run_churn_ml_pipeline()
