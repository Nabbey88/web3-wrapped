# moralis_evm.TransactionApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_transaction**](TransactionApi.md#get_transaction) | **GET** /transaction/{transaction_hash} | Get transaction by hash
[**get_transaction_verbose**](TransactionApi.md#get_transaction_verbose) | **GET** /transaction/{transaction_hash}/verbose | Get decoded transaction by hash
[**get_wallet_transactions**](TransactionApi.md#get_wallet_transactions) | **GET** /{address} | Get native transactions by wallet
[**get_wallet_transactions_verbose**](TransactionApi.md#get_wallet_transactions_verbose) | **GET** /{address}/verbose | Get decoded transactions by wallet


# **get_transaction**
> BlockTransaction get_transaction(transaction_hash, chain=chain, include=include)

Get transaction by hash

Get the contents of a transaction by the given transaction hash.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.block_transaction import BlockTransaction
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.include_list import IncludeList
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
    api_instance = moralis_evm.TransactionApi(api_client)
    transaction_hash = '0xdc85cb1b75fd09c2f6d001fea4aba83764193cbd7881a1fa8ccde350a5681109' # str | The transaction hash
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    include =  # IncludeList | If the result should contain the internal transactions. (optional) (default to )

    try:
        # Get transaction by hash
        api_response = api_instance.get_transaction(transaction_hash, chain=chain, include=include)
        print("The response of TransactionApi->get_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transaction_hash** | **str**| The transaction hash | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **include** | [**IncludeList**](.md)| If the result should contain the internal transactions. | [optional] [default to ]

### Return type

[**BlockTransaction**](BlockTransaction.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transaction details by transaction hash |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_transaction_verbose**
> BlockTransactionVerbose get_transaction_verbose(transaction_hash, chain=chain, include=include)

Get decoded transaction by hash

Get the contents of a transaction by the given transaction hash.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.block_transaction_verbose import BlockTransactionVerbose
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.include_list import IncludeList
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
    api_instance = moralis_evm.TransactionApi(api_client)
    transaction_hash = '0xdc85cb1b75fd09c2f6d001fea4aba83764193cbd7881a1fa8ccde350a5681109' # str | The transaction hash
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    include =  # IncludeList | If the result should contain the internal transactions. (optional) (default to )

    try:
        # Get decoded transaction by hash
        api_response = api_instance.get_transaction_verbose(transaction_hash, chain=chain, include=include)
        print("The response of TransactionApi->get_transaction_verbose:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_transaction_verbose: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **transaction_hash** | **str**| The transaction hash | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **include** | [**IncludeList**](.md)| If the result should contain the internal transactions. | [optional] [default to ]

### Return type

[**BlockTransactionVerbose**](BlockTransactionVerbose.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transaction details by transaction hash |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_transactions**
> TransactionCollection get_wallet_transactions(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, order=order, limit=limit, include=include)

Get native transactions by wallet

Get native transactions ordered by block number in descending order.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.include_list import IncludeList
from moralis_evm.models.order_list import OrderList
from moralis_evm.models.transaction_collection import TransactionCollection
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
    api_instance = moralis_evm.TransactionApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address of the wallet
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from which to get the transactions. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    limit = 56 # int | The desired page size of the result. (optional)
    include =  # IncludeList | If the result should contain the internal transactions. (optional) (default to )

    try:
        # Get native transactions by wallet
        api_response = api_instance.get_wallet_transactions(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, order=order, limit=limit, include=include)
        print("The response of TransactionApi->get_wallet_transactions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_wallet_transactions: %s\n" % e)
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
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **include** | [**IncludeList**](.md)| If the result should contain the internal transactions. | [optional] [default to ]

### Return type

[**TransactionCollection**](TransactionCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of native transactions. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_transactions_verbose**
> TransactionCollectionVerbose get_wallet_transactions_verbose(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, include=include, cursor=cursor, order=order, limit=limit)

Get decoded transactions by wallet

Get native transactions and logs ordered by block number in descending order.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.include_list import IncludeList
from moralis_evm.models.order_list import OrderList
from moralis_evm.models.transaction_collection_verbose import TransactionCollectionVerbose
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
    api_instance = moralis_evm.TransactionApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address of the wallet
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from which to get the transactions. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    include =  # IncludeList | If the result should contain the internal transactions. (optional) (default to )
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    limit = 56 # int | The desired page size of the result. (optional)

    try:
        # Get decoded transactions by wallet
        api_response = api_instance.get_wallet_transactions_verbose(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, include=include, cursor=cursor, order=order, limit=limit)
        print("The response of TransactionApi->get_wallet_transactions_verbose:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_wallet_transactions_verbose: %s\n" % e)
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
 **include** | [**IncludeList**](.md)| If the result should contain the internal transactions. | [optional] [default to ]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **limit** | **int**| The desired page size of the result. | [optional] 

### Return type

[**TransactionCollectionVerbose**](TransactionCollectionVerbose.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of native transactions. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

