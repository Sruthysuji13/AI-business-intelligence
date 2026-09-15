import numpy as np  # type: ignore


class FeatureSelectionService:

    def apply(self, df, target_column):

        # Separate target column
        target = df[target_column]

        features = df.drop(columns=[target_column])

        # Correlation only on feature columns
        corr = features.corr(numeric_only=True).abs()

        upper = corr.where(

            np.triu(
                np.ones(corr.shape),
                k=1
            ).astype(bool)

        )

        drop_columns = [

            column

            for column in upper.columns

            if any(upper[column] > 0.9)

        ]

        features = features.drop(columns=drop_columns)

        # Add target column back
        features[target_column] = target

        return features