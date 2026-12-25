# Strategy


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**name** | **str** |  | [optional] 
**version** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**end_customer_id** | **str** |  | [optional] 
**enabled** | **bool** |  | [optional] 
**format** | **str** |  | [optional] 
**spec** | **str** |  | [optional] 
**spec_yaml** | **str** |  | [optional] 
**class_name** | **str** |  | [optional] 
**config** | **str** |  | [optional] 
**signals** | **str** |  | [optional] 
**locked** | **bool** |  | [optional] 
**enc** | **bool** |  | [optional] 
**source_listing_id** | **int** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 
**created_by_id** | **int** |  | [optional] 

## Example

```python
from webrobot.models.strategy import Strategy

# TODO update the JSON string below
json = "{}"
# create an instance of Strategy from a JSON string
strategy_instance = Strategy.from_json(json)
# print the JSON string representation of the object
print(Strategy.to_json())

# convert the object into a dict
strategy_dict = strategy_instance.to_dict()
# create an instance of Strategy from a dict
strategy_from_dict = Strategy.from_dict(strategy_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


