from utils.dataset_loader import load_latest_dataset


class CorrelationService:

    def get_correlation_matrix(self):

        try:

            df, filename = load_latest_dataset()

            numeric_df = df.select_dtypes(include="number")

            correlation_matrix = numeric_df.corr()

            return {

                "success": True,

                "filename": filename,

                "correlation_matrix": correlation_matrix.round(3).to_dict()

            }

        except Exception as e:

            return {

                "success": False,

                "message": str(e)

            }