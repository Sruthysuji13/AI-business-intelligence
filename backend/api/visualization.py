from fastapi import APIRouter # type: ignore

from services.visualization_service import VisualizationService

router = APIRouter(
    prefix="/api/visualization",
    tags=["Visualization"]
)

visualization = VisualizationService()


@router.get("/histogram")
def histogram(column: str):

    return visualization.histogram(column)


@router.get("/bar")
def bar(x: str, y: str):

    return visualization.bar(x, y)


@router.get("/line")
def line(x: str, y: str):

    return visualization.line(x, y)


@router.get("/scatter")
def scatter(x: str, y: str):

    return visualization.scatter(x, y)


@router.get("/box")
def box(column: str):

    return visualization.box(column)


@router.get("/pie")
def pie(column: str):

    return visualization.pie(column)


@router.get("/heatmap")
def heatmap():

    return visualization.heatmap()