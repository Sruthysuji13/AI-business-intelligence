import pandas as pd  # type: ignore[import]
from utils.dataset_loader import load_latest_dataset


class ProfileService:

    def profile_dataset(self):

        try:
            df, filename = load_latest_dataset()

            profile = {

                "success": True,

                "filename": filename,

                "rows": len(df),

                "columns": len(df.columns),

                "column_names": df.columns.tolist(),

                "datatypes": df.dtypes.astype(str).to_dict(),

                "missing_values": df.isnull().sum().to_dict(),

                "duplicate_rows": int(df.duplicated().sum()),

                "memory_usage_kb": round(
                    df.memory_usage(deep=True).sum() / 1024,
                    2
                ),

                "numerical_columns": df.select_dtypes(
                    include="number"
                ).columns.tolist(),

                "categorical_columns": df.select_dtypes(
                    exclude="number"
                ).columns.tolist()

            }

            return profile

        except Exception as e:

            return {
                "success": False,
                "message": str(e)
            }