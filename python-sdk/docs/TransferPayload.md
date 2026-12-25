# TransferPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**organization_id** | **str** |  | [optional] 

## Example

```python
from webrobot.models.transfer_payload import TransferPayload

# TODO update the JSON string below
json = "{}"
# create an instance of TransferPayload from a JSON string
transfer_payload_instance = TransferPayload.from_json(json)
# print the JSON string representation of the object
print(TransferPayload.to_json())

# convert the object into a dict
transfer_payload_dict = transfer_payload_instance.to_dict()
# create an instance of TransferPayload from a dict
transfer_payload_from_dict = TransferPayload.from_dict(transfer_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


