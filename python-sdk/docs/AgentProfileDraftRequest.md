# AgentProfileDraftRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**context** | **str** |  | [optional] 
**profile_spec** | **str** |  | [optional] 
**note** | **str** |  | [optional] 

## Example

```python
from webrobot.models.agent_profile_draft_request import AgentProfileDraftRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AgentProfileDraftRequest from a JSON string
agent_profile_draft_request_instance = AgentProfileDraftRequest.from_json(json)
# print the JSON string representation of the object
print(AgentProfileDraftRequest.to_json())

# convert the object into a dict
agent_profile_draft_request_dict = agent_profile_draft_request_instance.to_dict()
# create an instance of AgentProfileDraftRequest from a dict
agent_profile_draft_request_from_dict = AgentProfileDraftRequest.from_dict(agent_profile_draft_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


