# InstallPayload


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**slug** | **str** |  | [optional] 

## Example

```python
from webrobot.models.install_payload import InstallPayload

# TODO update the JSON string below
json = "{}"
# create an instance of InstallPayload from a JSON string
install_payload_instance = InstallPayload.from_json(json)
# print the JSON string representation of the object
print(InstallPayload.to_json())

# convert the object into a dict
install_payload_dict = install_payload_instance.to_dict()
# create an instance of InstallPayload from a dict
install_payload_from_dict = InstallPayload.from_dict(install_payload_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


