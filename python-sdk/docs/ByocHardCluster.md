# ByocHardCluster


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **int** |  | [optional] 
**cluster_id** | **str** |  | [optional] 
**display_name** | **str** |  | [optional] 
**organization_id** | **str** |  | [optional] 
**org_name** | **str** |  | [optional] 
**endpoint** | **str** |  | [optional] 
**provider** | **str** |  | [optional] 
**region** | **str** |  | [optional] 
**channel** | **str** |  | [optional] 
**node_count** | **int** |  | [optional] 
**provisioning_status** | **str** |  | [optional] 
**license_status** | **str** |  | [optional] 
**entitlements_json** | **str** |  | [optional] 
**last_seen_at** | **datetime** |  | [optional] 
**last_metrics_json** | **str** |  | [optional] 
**setup_fee_paid** | **bool** |  | [optional] 
**price_per_node_eur** | **int** |  | [optional] 
**discount_percent** | **int** |  | [optional] 
**monthly_price_eur** | **int** |  | [optional] 
**provisioned_at** | **datetime** |  | [optional] 
**provisioned_by** | **str** |  | [optional] 
**heartbeat_secret_hash** | **str** |  | [optional] 
**access_request_id** | **int** |  | [optional] 
**hetzner_credential_id** | **int** |  | [optional] 
**dns_zone** | **str** |  | [optional] 
**hcloud_ssh_key_id** | **str** |  | [optional] 
**bastion_name** | **str** |  | [optional] 
**overlay_backend** | **str** |  | [optional] 
**node_ips** | **str** |  | [optional] 
**ssh_key_secret** | **str** |  | [optional] 
**ssh_key** | **str** |  | [optional] 
**ssh_credential_id** | **int** |  | [optional] 
**commitment_months** | **int** |  | [optional] 
**min_billable_nodes** | **int** |  | [optional] 
**commitment_until** | **str** |  | [optional] 
**trial_ends_at** | **str** |  | [optional] 
**billing_mode** | **str** |  | [optional] 
**license_paid_through** | **datetime** |  | [optional] 
**grace_days** | **int** |  | [optional] 
**tenancy_mode** | **str** |  | [optional] 
**notes** | **str** |  | [optional] 
**created_at** | **datetime** |  | [optional] 
**updated_at** | **datetime** |  | [optional] 

## Example

```python
from webrobot.models.byoc_hard_cluster import ByocHardCluster

# TODO update the JSON string below
json = "{}"
# create an instance of ByocHardCluster from a JSON string
byoc_hard_cluster_instance = ByocHardCluster.from_json(json)
# print the JSON string representation of the object
print(ByocHardCluster.to_json())

# convert the object into a dict
byoc_hard_cluster_dict = byoc_hard_cluster_instance.to_dict()
# create an instance of ByocHardCluster from a dict
byoc_hard_cluster_from_dict = ByocHardCluster.from_dict(byoc_hard_cluster_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


