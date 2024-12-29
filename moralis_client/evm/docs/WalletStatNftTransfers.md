# WalletStatNftTransfers

NFT transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of NFT transfers of a wallet | 

## Example

```python
from moralis_evm.models.wallet_stat_nft_transfers import WalletStatNftTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of WalletStatNftTransfers from a JSON string
wallet_stat_nft_transfers_instance = WalletStatNftTransfers.from_json(json)
# print the JSON string representation of the object
print(WalletStatNftTransfers.to_json())

# convert the object into a dict
wallet_stat_nft_transfers_dict = wallet_stat_nft_transfers_instance.to_dict()
# create an instance of WalletStatNftTransfers from a dict
wallet_stat_nft_transfers_from_dict = WalletStatNftTransfers.from_dict(wallet_stat_nft_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


