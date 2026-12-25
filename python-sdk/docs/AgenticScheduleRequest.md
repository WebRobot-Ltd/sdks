# AgenticScheduleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**cron_expr** | **str** |  | [optional] 
**start_request_json** | **str** |  | [optional] 
**secret_name** | **str** |  | [optional] 
**secret_key** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 

## Example

```python
from webrobot.models.agentic_schedule_request import AgenticScheduleRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AgenticScheduleRequest from a JSON string
agentic_schedule_request_instance = AgenticScheduleRequest.from_json(json)
# print the JSON string representation of the object
print(AgenticScheduleRequest.to_json())

# convert the object into a dict
agentic_schedule_request_dict = agentic_schedule_request_instance.to_dict()
# create an instance of AgenticScheduleRequest from a dict
agentic_schedule_request_from_dict = AgenticScheduleRequest.from_dict(agentic_schedule_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


