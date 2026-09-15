# from fastapi import APIRouter # type: ignore

# from services.encoding_service import EncodingService
# from services.scaling_service import ScalingService
# from services.feature_selection_service import FeatureSelectionService
# from services.split_service import SplitService

# router = APIRouter(
#     prefix="/api/feature-engineering",
#     tags=["Feature Engineering"]
# )

# encoding_service = EncodingService()

# scaling_service = ScalingService()

# selection_service = FeatureSelectionService()

# split_service = SplitService()


# @router.post("/encode")
# def encode():

#     return encoding_service.label_encode()


# @router.post("/scale")
# def scale():

#     return scaling_service.standard_scale()


# @router.post("/select-features")
# def select_features():

#     return selection_service.correlation_selection()


# @router.post("/train-test-split")
# def split():

#     return split_service.split_dataset()