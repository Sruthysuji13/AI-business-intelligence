from backend.storage.pipeline_store import get_pipeline


class PipelineService:

    def apply_pipeline(self, pipeline_id):

        pipeline = get_pipeline(pipeline_id)

        if pipeline is None:

            return {

                "success": False,

                "message": "Pipeline not found."

            }

        executed_steps = []

        for step in pipeline["steps"]:

            executed_steps.append({

                "step": step["step"],

                "method": step["method"],

                "status": "completed"

            })

        return {

            "success": True,

            "message": "Pipeline executed successfully.",

            "executed_steps": executed_steps

        }