# PipelineDraftRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context** | **str** |  | [optional] 
**pipeline_name** | **str** |  | [optional] 
**pipeline_yaml** | **str** |  | [optional] 
**note** | **str** |  | [optional] 

## Example

```python
from webrobot.models.pipeline_draft_request import PipelineDraftRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PipelineDraftRequest from a JSON string
pipeline_draft_request_instance = PipelineDraftRequest.from_json(json)
# print the JSON string representation of the object
print(PipelineDraftRequest.to_json())

# convert the object into a dict
pipeline_draft_request_dict = pipeline_draft_request_instance.to_dict()
# create an instance of PipelineDraftRequest from a dict
pipeline_draft_request_from_dict = PipelineDraftRequest.from_dict(pipeline_draft_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


