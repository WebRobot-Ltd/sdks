# CreatePayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_id** | **str** |  | [optional] 
**tenant_id** | **str** |  | [optional] 
**profile_id** | **int** |  | [optional] 
**vm_count** | **int** |  | [optional] 
**namespace** | **str** |  | [optional] 
**hetzner_token** | **str** |  | [optional] 
**telegram_bot_token** | **str** |  | [optional] 
**claude_token** | **str** |  | [optional] 

## Example

```python
from webrobot.models.create_payload import CreatePayload

# TODO update the JSON string below
json = "{}"
# create an instance of CreatePayload from a JSON string
create_payload_instance = CreatePayload.from_json(json)
# print the JSON string representation of the object
print(CreatePayload.to_json())

# convert the object into a dict
create_payload_dict = create_payload_instance.to_dict()
# create an instance of CreatePayload from a dict
create_payload_from_dict = CreatePayload.from_dict(create_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


