# moralis_evm.GetTransfersApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_nft_contract_transfers**](GetTransfersApi.md#get_nft_contract_transfers) | **GET** /nft/{address}/transfers | Get NFT transfers by contract
[**get_nft_transfers**](GetTransfersApi.md#get_nft_transfers) | **GET** /nft/{address}/{token_id}/transfers | Get NFT transfers by token ID
[**get_wallet_nft_transfers**](GetTransfersApi.md#get_wallet_nft_transfers) | **GET** /{address}/nft/transfers | Get NFT transfers by wallet


# **get_nft_contract_transfers**
> NftTransferCollection get_nft_contract_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, format=format, limit=limit, order=order, cursor=cursor)

Get NFT transfers by contract

Get transfers of NFTs for a given contract and other parameters.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetTransfersApi(api_client)
    address = '0xb47e3cd837dDF8e4c57F05d70Ab865de6e193BBB' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from where to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from where to get the transfers. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by contract
        api_response = api_instance.get_nft_contract_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, format=format, limit=limit, order=order, cursor=cursor)
        print("The response of GetTransfersApi->get_nft_contract_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetTransfersApi->get_nft_contract_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from where to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **int**| The maximum block number from where to get the transfers. * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **from_date** | **str**| The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_transfers**
> NftTransferCollection get_nft_transfers(address, token_id, chain=chain, format=format, limit=limit, order=order, cursor=cursor)

Get NFT transfers by token ID

Get transfers of an NFT given a contract address and token ID.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetTransfersApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '1' # str | The ID of the token
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by token ID
        api_response = api_instance.get_nft_transfers(address, token_id, chain=chain, format=format, limit=limit, order=order, cursor=cursor)
        print("The response of GetTransfersApi->get_nft_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetTransfersApi->get_nft_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The ID of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_nft_transfers**
> NftTransferCollection get_wallet_nft_transfers(address, chain=chain, contract_addresses=contract_addresses, format=format, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)

Get NFT transfers by wallet

Get transfers of NFTs given the wallet and other parameters.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.nft_transfer_collection import NftTransferCollection
from moralis_evm.models.order_list import OrderList
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetTransfersApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address of the sender or recipient of the transfers
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    contract_addresses = ['contract_addresses_example'] # List[str] | List of contract addresses of transfers (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | To get the reserves at this block number (optional)
    from_date = 'from_date_example' # str | The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get NFT transfers by wallet
        api_response = api_instance.get_wallet_nft_transfers(address, chain=chain, contract_addresses=contract_addresses, format=format, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)
        print("The response of GetTransfersApi->get_wallet_nft_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetTransfersApi->get_wallet_nft_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address of the sender or recipient of the transfers | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **contract_addresses** | [**List[str]**](str.md)| List of contract addresses of transfers | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| To get the reserves at this block number | [optional] 
 **from_date** | **str**| The date from where to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**NftTransferCollection**](NftTransferCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFT transfers |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

