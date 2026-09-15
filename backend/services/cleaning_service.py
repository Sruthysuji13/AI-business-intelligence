from utils.dataset_loader import load_latest_dataset


class CleaningService:

    def analyze_dataset(self):

        try:

            df, filename = load_latest_dataset()

            missing_values = df.isnull().sum().to_dict()

            duplicate_rows = int(df.duplicated().sum())

            outliers = {}

            numeric_columns = df.select_dtypes(include="number").columns

            for column in numeric_columns:

                q1 = df[column].quantile(0.25)
                q3 = df[column].quantile(0.75)

                iqr = q3 - q1

                lower = q1 - (1.5 * iqr)
                upper = q3 + (1.5 * iqr)

                count = int(
                    ((df[column] < lower) | (df[column] > upper)).sum()
                )

                outliers[column] = count

            return {

                "success": True,

                "filename": filename,

                "missing_values": missing_values,

                "duplicate_rows": duplicate_rows,

                "outliers": outliers

            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)

            }