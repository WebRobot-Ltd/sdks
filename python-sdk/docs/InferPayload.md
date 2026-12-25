# InferPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**prompt** | **str** |  | [optional] 
**system_prompt** | **str** |  | [optional] 
**provider** | **str** |  | [optional] 
**model** | **str** |  | [optional] 
**base_url** | **str** |  | [optional] 
**app_user_email** | **str** |  | [optional] 

## Example

```python
from webrobot.models.infer_payload import InferPayload

# TODO update the JSON string below
json = "{}"
# create an instance of InferPayload from a JSON string
infer_payload_instance = InferPayload.from_json(json)
# print the JSON string representation of the object
print(InferPayload.to_json())

# convert the object into a dict
infer_payload_dict = infer_payload_instance.to_dict()
# create an instance of InferPayload from a dict
infer_payload_from_dict = InferPayload.from_dict(infer_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


