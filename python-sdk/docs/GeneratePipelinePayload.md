# GeneratePipelinePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prompt** | **str** |  | [optional] 
**provider** | **str** |  | [optional] 

## Example

```python
from webrobot.models.generate_pipeline_payload import GeneratePipelinePayload

# TODO update the JSON string below
json = "{}"
# create an instance of GeneratePipelinePayload from a JSON string
generate_pipeline_payload_instance = GeneratePipelinePayload.from_json(json)
# print the JSON string representation of the object
print(GeneratePipelinePayload.to_json())

# convert the object into a dict
generate_pipeline_payload_dict = generate_pipeline_payload_instance.to_dict()
# create an instance of GeneratePipelinePayload from a dict
generate_pipeline_payload_from_dict = GeneratePipelinePayload.from_dict(generate_pipeline_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


