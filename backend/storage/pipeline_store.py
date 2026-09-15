import uuid

pipeline_store = {} 


def save_pipeline(pipeline):

    pipeline_id = str(uuid.uuid4())

    pipeline_store[pipeline_id] = pipeline

    return pipeline_id


def get_pipeline(pipeline_id):

    return pipeline_store.get(pipeline_id)