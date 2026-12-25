# EsIndexRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**index** | **str** |  | [optional] 
**es_host** | **str** |  | [optional] 
**es_port** | **str** |  | [optional] 
**es_scheme** | **str** |  | [optional] 
**es_user** | **str** |  | [optional] 
**es_password** | **str** |  | [optional] 
**es_api_key** | **str** |  | [optional] 
**cloud_credential_id** | **str** |  | [optional] 
**id_field** | **str** |  | [optional] 
**exclude_fields** | **str** |  | [optional] 
**batch_size** | **str** |  | [optional] 
**max_rows** | **str** |  | [optional] 
**org_scoped** | **str** |  | [optional] 

## Example

```python
from webrobot.models.es_index_request import EsIndexRequest

# TODO update the JSON string below
json = "{}"
# create an instance of EsIndexRequest from a JSON string
es_index_request_instance = EsIndexRequest.from_json(json)
# print the JSON string representation of the object
print(EsIndexRequest.to_json())

# convert the object into a dict
es_index_request_dict = es_index_request_instance.to_dict()
# create an instance of EsIndexRequest from a dict
es_index_request_from_dict = EsIndexRequest.from_dict(es_index_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


