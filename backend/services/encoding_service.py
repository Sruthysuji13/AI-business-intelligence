import pandas as pd  # type: ignore


class EncodingService:

    def apply(self, df: pd.DataFrame):

        categorical_columns = df.select_dtypes(
            exclude="number"
        ).columns

        for column in categorical_columns:

            df[column] = pd.factorize(df[column])[0]

        return df