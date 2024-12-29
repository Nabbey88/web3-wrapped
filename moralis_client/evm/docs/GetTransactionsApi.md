# moralis_evm.GetTransactionsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_token_transfers**](GetTransactionsApi.md#get_token_transfers) | **GET** /erc20/{address}/transfers | Get ERC20 token transactions by contract
[**get_wallet_token_transfers**](GetTransactionsApi.md#get_wallet_token_transfers) | **GET** /{address}/erc20/transfers | Get ERC20 token transactions by wallet


# **get_token_transfers**
> Erc20TransactionCollection get_token_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)

Get ERC20 token transactions by contract

Get ERC20 token transactions from a contract ordered by block number in descending order.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_transaction_collection import Erc20TransactionCollection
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
    api_instance = moralis_evm.GetTransactionsApi(api_client)
    address = '0x7d1afa7b718fb893db30a3abc0cfc608aacfebb0' # str | The address of the token contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from which to get the transfers. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get ERC20 token transactions by contract
        api_response = api_instance.get_token_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, limit=limit, order=order, cursor=cursor)
        print("The response of GetTransactionsApi->get_token_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetTransactionsApi->get_token_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the token contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **int**| The maximum block number from which to get the transfers. * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get transfers up until this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**Erc20TransactionCollection**](Erc20TransactionCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of token contract transactions. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_token_transfers**
> Erc20TransactionCollection get_wallet_token_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, contract_addresses=contract_addresses, limit=limit, order=order, cursor=cursor)

Get ERC20 token transactions by wallet

Get ERC20 token transactions ordered by block number in descending order.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_transaction_collection import Erc20TransactionCollection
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
    api_instance = moralis_evm.GetTransactionsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address of the wallet
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from which to get the transactions. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    contract_addresses = ['contract_addresses_example'] # List[str] | List of contract addresses of transfers (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get ERC20 token transactions by wallet
        api_response = api_instance.get_wallet_token_transfers(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, contract_addresses=contract_addresses, limit=limit, order=order, cursor=cursor)
        print("The response of GetTransactionsApi->get_wallet_token_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetTransactionsApi->get_wallet_token_transfers: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the wallet | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transactions * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **int**| The maximum block number from which to get the transactions. * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **from_date** | **str**| The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **contract_addresses** | [**List[str]**](str.md)| List of contract addresses of transfers | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**Erc20TransactionCollection**](Erc20TransactionCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of token transactions. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

