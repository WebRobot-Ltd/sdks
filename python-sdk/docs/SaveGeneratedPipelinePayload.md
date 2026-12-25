# SaveGeneratedPipelinePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pipeline_name** | **str** |  | [optional] 
**pipeline_yaml** | **str** |  | [optional] 
**execute** | **bool** |  | [optional] 
**dataset_id** | **int** |  | [optional] 
**engine** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**agent_id** | **int** |  | [optional] 

## Example

```python
from webrobot.models.save_generated_pipeline_payload import SaveGeneratedPipelinePayload

# TODO update the JSON string below
json = "{}"
# create an instance of SaveGeneratedPipelinePayload from a JSON string
save_generated_pipeline_payload_instance = SaveGeneratedPipelinePayload.from_json(json)
# print the JSON string representation of the object
print(SaveGeneratedPipelinePayload.to_json())

# convert the object into a dict
save_generated_pipeline_payload_dict = save_generated_pipeline_payload_instance.to_dict()
# create an instance of SaveGeneratedPipelinePayload from a dict
save_generated_pipeline_payload_from_dict = SaveGeneratedPipelinePayload.from_dict(save_generated_pipeline_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


