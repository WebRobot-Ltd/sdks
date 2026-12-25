# ChatHostPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_id** | **str** |  | [optional] 
**action** | **str** |  | [optional] 

## Example

```python
from webrobot.models.chat_host_payload import ChatHostPayload

# TODO update the JSON string below
json = "{}"
# create an instance of ChatHostPayload from a JSON string
chat_host_payload_instance = ChatHostPayload.from_json(json)
# print the JSON string representation of the object
print(ChatHostPayload.to_json())

# convert the object into a dict
chat_host_payload_dict = chat_host_payload_instance.to_dict()
# create an instance of ChatHostPayload from a dict
chat_host_payload_from_dict = ChatHostPayload.from_dict(chat_host_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


