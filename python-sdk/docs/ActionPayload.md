# ActionPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** |  | [optional] 

## Example

```python
from webrobot.models.action_payload import ActionPayload

# TODO update the JSON string below
json = "{}"
# create an instance of ActionPayload from a JSON string
action_payload_instance = ActionPayload.from_json(json)
# print the JSON string representation of the object
print(ActionPayload.to_json())

# convert the object into a dict
action_payload_dict = action_payload_instance.to_dict()
# create an instance of ActionPayload from a dict
action_payload_from_dict = ActionPayload.from_dict(action_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


