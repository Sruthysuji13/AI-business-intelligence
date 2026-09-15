import uuid
import pandas as pd  # type: ignore

from utils.dataset_loader import load_latest_dataset
from models.ml_request import MLRecommendationRequest
from storage.pipeline_store import pipeline_store


MODEL_RECOMMENDATIONS = {

    "binary_classification": [

        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
        "XGBoost"

    ],

    "multiclass_classification": [

        "Decision Tree",
        "Random Forest",
        "XGBoost",
        "SVM"

    ],

    "regression": [

        "Linear Regression",
        "Random Forest Regressor",
        "Gradient Boosting Regressor",
        "XGBoost Regressor"

    ],

    "forecasting": [

        "ARIMA",
        "Prophet",
        "LSTM"

    ]

}


class MLRecommendationService:

    def recommend(self, request: MLRecommendationRequest):

        try:

            df, filename = load_latest_dataset()

            # ----------------------------
            # Target Column
            # ----------------------------

            if request.target_column and request.target_column.strip():

                if request.target_column not in df.columns:

                    return {

                        "success": False,

                        "message": f"Target column '{request.target_column}' not found."

                    }

                target_column = request.target_column

            else:

                target_column = df.columns[-1]

            target = df[target_column]

            feature_columns = [

                column

                for column in df.columns

                if column != target_column

            ]

            unique_classes = int(target.nunique())

            target_dtype = str(target.dtype)

            # ----------------------------
            # Problem Detection
            # ----------------------------

            if pd.api.types.is_datetime64_any_dtype(target):

                problem_type = "forecasting"

                reason = "Target column is a datetime column."

            elif pd.api.types.is_numeric_dtype(target):

                if unique_classes <= 2:

                    problem_type = "binary_classification"

                    reason = "Numeric target with two unique values."

                elif unique_classes <= 20:

                    problem_type = "multiclass_classification"

                    reason = f"Numeric target with {unique_classes} classes."

                else:

                    problem_type = "regression"

                    reason = "Continuous numeric target."

            else:

                if unique_classes <= 2:

                    problem_type = "binary_classification"

                    reason = "Categorical target with two classes."

                else:

                    problem_type = "multiclass_classification"

                    reason = "Categorical target with multiple classes."

            # ----------------------------
            # Recommended Cleaning
            # ----------------------------

            cleaning_steps = []

            if df.isnull().sum().sum() > 0:

                cleaning_steps.append("Handle Missing Values")

            if df.duplicated().sum() > 0:

                cleaning_steps.append("Remove Duplicate Rows")

            # ----------------------------
            # Recommended Feature Engineering
            # ----------------------------

            feature_engineering = []

            categorical_columns = df.select_dtypes(
                exclude="number"
            ).columns.tolist()

            categorical_columns = [

                c for c in categorical_columns

                if c != target_column

            ]

            if categorical_columns:

                feature_engineering.append("Label Encoding")

            numeric_columns = df.select_dtypes(
                include="number"
            ).columns.tolist()

            if len(numeric_columns) > 0:

                feature_engineering.append("Standard Scaling")

            feature_engineering.append("Correlation-based Feature Selection")

            # ----------------------------
            # Evaluation Metrics
            # ----------------------------

            if problem_type in [

                "binary_classification",

                "multiclass_classification"

            ]:

                metrics = [

                    "Accuracy",

                    "Precision",

                    "Recall",

                    "F1 Score",

                    "Confusion Matrix"

                ]

            elif problem_type == "regression":

                metrics = [

                    "MAE",

                    "MSE",

                    "RMSE",

                    "R² Score"

                ]

            else:

                metrics = [

                    "MAE",

                    "RMSE",

                    "MAPE"

                ]

            # ----------------------------
            # Pipeline
            # ----------------------------

            pipeline_id = str(uuid.uuid4())

            pipeline = {

                "target_column": target_column,

                "problem_type": problem_type,

                "cleaning": cleaning_steps,

                "feature_engineering": feature_engineering,

                "models": MODEL_RECOMMENDATIONS[problem_type]

            }

            pipeline_store[pipeline_id] = pipeline

            # ----------------------------
            # Response
            # ----------------------------

            return {

                "success": True,

                "filename": filename,

                "pipeline_id": pipeline_id,

                "target_column": target_column,

                "target_datatype": target_dtype,

                "problem_type": problem_type,

                "reason": reason,

                "samples": len(df),

                "features": len(feature_columns),

                "feature_columns": feature_columns,

                "number_of_classes": unique_classes,

                "recommended_cleaning": cleaning_steps,

                "recommended_feature_engineering": feature_engineering,

                "recommended_models": MODEL_RECOMMENDATIONS[problem_type],

                "recommended_metrics": metrics

            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)

            }