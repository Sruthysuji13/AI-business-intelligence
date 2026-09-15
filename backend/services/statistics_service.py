from utils.dataset_loader import load_latest_dataset


class StatisticsService:

    def get_statistics(self):

        df, filename = load_latest_dataset()

        numeric_df = df.select_dtypes(include="number")

        statistics = {}

        for column in numeric_df.columns:

            statistics[column] = {

                "mean": float(numeric_df[column].mean()),

                "median": float(numeric_df[column].median()),

                "mode": numeric_df[column].mode().tolist(),

                "min": float(numeric_df[column].min()),

                "max": float(numeric_df[column].max()),

                "variance": float(numeric_df[column].var()),

                "std": float(numeric_df[column].std()),

                "skewness": float(numeric_df[column].skew()),

                "kurtosis": float(numeric_df[column].kurt())

            }

        return {

            "success": True,

            "filename": filename,

            "statistics": statistics

        }