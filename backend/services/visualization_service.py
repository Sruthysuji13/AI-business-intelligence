from utils.dataset_loader import load_latest_dataset
import plotly.express as px # type: ignore
import json


class VisualizationService:

    def histogram(self, column):

        df, _ = load_latest_dataset()

        fig = px.histogram(df, x=column)

        return json.loads(fig.to_json())


    def bar(self, x, y):

        df, _ = load_latest_dataset()

        fig = px.bar(df, x=x, y=y)

        return json.loads(fig.to_json())


    def line(self, x, y):

        df, _ = load_latest_dataset()

        fig = px.line(df, x=x, y=y)

        return json.loads(fig.to_json())


    def scatter(self, x, y):

        df, _ = load_latest_dataset()

        fig = px.scatter(df, x=x, y=y)

        return json.loads(fig.to_json())


    def box(self, column):

        df, _ = load_latest_dataset()

        fig = px.box(df, y=column)

        return json.loads(fig.to_json())


    def pie(self, column):

        df, _ = load_latest_dataset()

        counts = df[column].value_counts().reset_index()

        counts.columns = [column, "Count"]

        fig = px.pie(
            counts,
            names=column,
            values="Count"
        )

        return json.loads(fig.to_json())


    def heatmap(self):

        df, _ = load_latest_dataset()

        corr = df.corr(numeric_only=True)

        fig = px.imshow(
            corr,
            text_auto=True,
            aspect="auto"
        )

        return json.loads(fig.to_json())