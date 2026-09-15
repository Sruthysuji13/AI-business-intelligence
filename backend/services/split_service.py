from sklearn.model_selection import train_test_split  # type: ignore


class SplitService:

    def apply(self, df, target_column):

        X = df.drop(columns=[target_column])

        y = df[target_column]

        X_train, X_test, y_train, y_test = train_test_split(

            X,

            y,

            test_size=0.2,

            random_state=42

        )

        return {

            "X_train": X_train,

            "X_test": X_test,

            "y_train": y_train,

            "y_test": y_test

        }