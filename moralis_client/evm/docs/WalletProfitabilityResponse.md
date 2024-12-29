# WalletProfitabilityResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**result** | [**List[WalletProfitabilityTokenData]**](WalletProfitabilityTokenData.md) | List of tokens traded with their respective profitability data. | [optional] 

## Example

```python
from moralis_evm.models.wallet_profitability_response import WalletProfitabilityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WalletProfitabilityResponse from a JSON string
wallet_profitability_response_instance = WalletProfitabilityResponse.from_json(json)
# print the JSON string representation of the object
print(WalletProfitabilityResponse.to_json())

# convert the object into a dict
wallet_profitability_response_dict = wallet_profitability_response_instance.to_dict()
# create an instance of WalletProfitabilityResponse from a dict
wallet_profitability_response_from_dict = WalletProfitabilityResponse.from_dict(wallet_profitability_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


