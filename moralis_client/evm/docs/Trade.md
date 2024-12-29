# Trade


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The transaction hash | 
**transaction_index** | **str** | The transaction index | 
**token_ids** | **List[str]** | The token ID(s) traded | 
**seller_address** | **str** | The address that sold the NFT | 
**buyer_address** | **str** | The address that bought the NFT | 
**token_address** | **str** | The address of the NFT contract | 
**marketplace_address** | **str** | The address of the contract that traded the NFT | 
**price_token_address** | **str** | The address of the token used to pay for the NFT | [optional] 
**price** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number of the transaction | 
**block_hash** | **str** | The block hash | 

## Example

```python
from moralis_evm.models.trade import Trade

# TODO update the JSON string below
json = "{}"
# create an instance of Trade from a JSON string
trade_instance = Trade.from_json(json)
# print the JSON string representation of the object
print(Trade.to_json())

# convert the object into a dict
trade_dict = trade_instance.to_dict()
# create an instance of Trade from a dict
trade_from_dict = Trade.from_dict(trade_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


