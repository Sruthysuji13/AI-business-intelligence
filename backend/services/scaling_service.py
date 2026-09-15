from sklearn.preprocessing import StandardScaler  # type: ignore


class ScalingService:

    def apply(self, df):

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns

        scaler = StandardScaler()

        df[numeric_columns] = scaler.fit_transform(

            df[numeric_columns]

        )

        return df