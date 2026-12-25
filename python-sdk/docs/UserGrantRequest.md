# UserGrantRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**email** | **str** |  | [optional] 
**credits** | **int** |  | [optional] 
**note** | **str** |  | [optional] 
**ref** | **str** |  | [optional] 

## Example

```python
from webrobot.models.user_grant_request import UserGrantRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UserGrantRequest from a JSON string
user_grant_request_instance = UserGrantRequest.from_json(json)
# print the JSON string representation of the object
print(UserGrantRequest.to_json())

# convert the object into a dict
user_grant_request_dict = user_grant_request_instance.to_dict()
# create an instance of UserGrantRequest from a dict
user_grant_request_from_dict = UserGrantRequest.from_dict(user_grant_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


