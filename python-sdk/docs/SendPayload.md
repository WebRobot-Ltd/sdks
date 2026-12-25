# SendPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**to** | **str** |  | [optional] 
**cc** | **str** |  | [optional] 
**subject** | **str** |  | [optional] 
**body** | **str** |  | [optional] 
**html** | **bool** |  | [optional] 
**organization_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.send_payload import SendPayload

# TODO update the JSON string below
json = "{}"
# create an instance of SendPayload from a JSON string
send_payload_instance = SendPayload.from_json(json)
# print the JSON string representation of the object
print(SendPayload.to_json())

# convert the object into a dict
send_payload_dict = send_payload_instance.to_dict()
# create an instance of SendPayload from a dict
send_payload_from_dict = SendPayload.from_dict(send_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


