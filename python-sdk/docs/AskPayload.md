# AskPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**question** | **str** |  | [optional] 
**context** | **str** |  | [optional] 
**channel** | **str** |  | [optional] 
**timeout_sec** | **int** |  | [optional] 
**organization_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.ask_payload import AskPayload

# TODO update the JSON string below
json = "{}"
# create an instance of AskPayload from a JSON string
ask_payload_instance = AskPayload.from_json(json)
# print the JSON string representation of the object
print(AskPayload.to_json())

# convert the object into a dict
ask_payload_dict = ask_payload_instance.to_dict()
# create an instance of AskPayload from a dict
ask_payload_from_dict = AskPayload.from_dict(ask_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


