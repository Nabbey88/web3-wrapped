# moralis_evm.TokenApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_aggregated_token_pair_stats**](TokenApi.md#get_aggregated_token_pair_stats) | **GET** /erc20/{token_address}/pairs/stats | Get aggregated token pair statistics by address
[**get_historical_token_holders**](TokenApi.md#get_historical_token_holders) | **GET** /erc20/{tokenAddress}/holders/historical | Get holders summary by token address.
[**get_multiple_token_prices**](TokenApi.md#get_multiple_token_prices) | **POST** /erc20/prices | Get Multiple ERC20 token prices
[**get_pair_candlesticks**](TokenApi.md#get_pair_candlesticks) | **GET** /pairs/{address}/ohlcv | Get OHLCV by pair address
[**get_pair_stats**](TokenApi.md#get_pair_stats) | **GET** /pairs/{address}/stats | Get pair stats
[**get_snipers_by_pair_address**](TokenApi.md#get_snipers_by_pair_address) | **GET** /pairs/{address}/snipers | Get snipers by pair address.
[**get_swaps_by_pair_address**](TokenApi.md#get_swaps_by_pair_address) | **GET** /pairs/{address}/swaps | Get swap transactions by pair address.
[**get_swaps_by_token_address**](TokenApi.md#get_swaps_by_token_address) | **GET** /erc20/{address}/swaps | Get swap transactions by token address.
[**get_token_holders**](TokenApi.md#get_token_holders) | **GET** /erc20/{tokenAddress}/holders | Get holders summary by token address.
[**get_token_metadata**](TokenApi.md#get_token_metadata) | **GET** /erc20/metadata | Get ERC20 token metadata by contract
[**get_token_metadata_by_symbol**](TokenApi.md#get_token_metadata_by_symbol) | **GET** /erc20/metadata/symbols | Get ERC20 token metadata by symbols
[**get_token_owners**](TokenApi.md#get_token_owners) | **GET** /erc20/{token_address}/owners | Get ERC20 token owners by contract
[**get_token_pairs**](TokenApi.md#get_token_pairs) | **GET** /erc20/{token_address}/pairs | Get token pairs by address
[**get_token_price**](TokenApi.md#get_token_price) | **GET** /erc20/{address}/price | Get ERC20 token price
[**get_token_stats**](TokenApi.md#get_token_stats) | **GET** /erc20/{address}/stats | Get the erc20 token stats
[**get_token_transfers**](TokenApi.md#get_token_transfers) | **GET** /erc20/{address}/transfers | Get ERC20 token transactions by contract
[**get_top_profitable_wallet_per_token**](TokenApi.md#get_top_profitable_wallet_per_token) | **GET** /erc20/{address}/top-gainers | Get Top Profitable Wallets for a Token
[**get_wallet_token_balances**](TokenApi.md#get_wallet_token_balances) | **GET** /{address}/erc20 | Get ERC20 token balance by wallet
[**get_wallet_token_transfers**](TokenApi.md#get_wallet_token_transfers) | **GET** /{address}/erc20/transfers | Get ERC20 token transactions by wallet
[**search_tokens**](TokenApi.md#search_tokens) | **GET** /tokens/search | Search for tokens based on contract address, token name or token symbol. Premium endpoint available as an add-on. Please contact support for access details.


# **get_aggregated_token_pair_stats**
> TokenSupportedPairsStatsResponse get_aggregated_token_pair_stats(token_address, chain)

Get aggregated token pair statistics by address

Get aggregated statistics across supported pairs of a token.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.token_supported_pairs_stats_response import TokenSupportedPairsStatsResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    token_address = 'token_address_example' # str | The address of the token
    chain = eth # ChainList | The chain to query (default to eth)

    try:
        # Get aggregated token pair statistics by address
        api_response = api_instance.get_aggregated_token_pair_stats(token_address, chain)
        print("The response of TokenApi->get_aggregated_token_pair_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_aggregated_token_pair_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The address of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [default to eth]

### Return type

[**TokenSupportedPairsStatsResponse**](TokenSupportedPairsStatsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the statistics for supported pairs of the token. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_historical_token_holders**
> TokenHolderTimelineResult get_historical_token_holders(token_address, from_date, to_date, time_frame, chain=chain, limit=limit, cursor=cursor)

Get holders summary by token address.

Get token holder summary

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.token_holder_timeline_result import TokenHolderTimelineResult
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
    api_instance = moralis_evm.TokenApi(api_client)
    token_address = '0x7d1afa7b718fb893db30a3abc0cfc608aacfebb0' # str | The chain to query
    from_date = 'from_date_example' # str | The starting date (format in seconds or datestring accepted by momentjs) * Provide the param 'fromBlock' or 'fromDate' * If 'fromDate' and 'fromBlock' are provided, 'fromBlock' will be used. 
    to_date = 'to_date_example' # str | The ending date (format in seconds or datestring accepted by momentjs) * Provide the param 'toBlock' or 'toDate' * If 'toDate' and 'toBlock' are provided, 'toBlock' will be used. 
    time_frame = 1min # str | The time frame to group the data by (default to 1min)
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The number of results to return (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page) (optional)

    try:
        # Get holders summary by token address.
        api_response = api_instance.get_historical_token_holders(token_address, from_date, to_date, time_frame, chain=chain, limit=limit, cursor=cursor)
        print("The response of TokenApi->get_historical_token_holders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_historical_token_holders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The chain to query | 
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;fromBlock&#39; or &#39;fromDate&#39; * If &#39;fromDate&#39; and &#39;fromBlock&#39; are provided, &#39;fromBlock&#39; will be used.  | 
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;toBlock&#39; or &#39;toDate&#39; * If &#39;toDate&#39; and &#39;toBlock&#39; are provided, &#39;toBlock&#39; will be used.  | 
 **time_frame** | **str**| The time frame to group the data by | [default to 1min]
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The number of results to return | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page) | [optional] 

### Return type

[**TokenHolderTimelineResult**](TokenHolderTimelineResult.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_multiple_token_prices**
> List[Erc20Price] get_multiple_token_prices(get_multiple_token_prices_dto, chain=chain, include=include, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)

Get Multiple ERC20 token prices

Returns an array of token prices denominated in the blockchain's native token and USD for a given token contract address

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_price import Erc20Price
from moralis_evm.models.get_multiple_token_prices_dto import GetMultipleTokenPricesDto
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
    api_instance = moralis_evm.TokenApi(api_client)
    get_multiple_token_prices_dto = moralis_evm.GetMultipleTokenPricesDto() # GetMultipleTokenPricesDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    include =  # str | If the result should contain the 24hr percent change (optional) (default to )
    max_token_inactivity = 3.4 # float | Exclude tokens inactive for more than the given amount of days (optional)
    min_pair_side_liquidity_usd = 3.4 # float | Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. (optional)

    try:
        # Get Multiple ERC20 token prices
        api_response = api_instance.get_multiple_token_prices(get_multiple_token_prices_dto, chain=chain, include=include, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)
        print("The response of TokenApi->get_multiple_token_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_multiple_token_prices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **get_multiple_token_prices_dto** | [**GetMultipleTokenPricesDto**](GetMultipleTokenPricesDto.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **include** | **str**| If the result should contain the 24hr percent change | [optional] [default to ]
 **max_token_inactivity** | **float**| Exclude tokens inactive for more than the given amount of days | [optional] 
 **min_pair_side_liquidity_usd** | **float**| Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. | [optional] 

### Return type

[**List[Erc20Price]**](Erc20Price.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an array of token prices denominated in the blockchain&#39;s native token and USD for a given token contract address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pair_candlesticks**
> CandleSticksResponse get_pair_candlesticks(address, timeframe, currency, from_date, to_date, chain=chain, limit=limit, cursor=cursor)

Get OHLCV by pair address

Get the OHLCV candle stick by using pair address

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.candle_sticks_response import CandleSticksResponse
from moralis_evm.models.chain_list import ChainList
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = 'address_example' # str | The pair address
    timeframe = 1h # str | The timeframe (default to 1h)
    currency = usd # str | The currency (default to usd)
    from_date = 'from_date_example' # str | The starting date (format in seconds or datestring accepted by momentjs) * Provide the param 'fromBlock' or 'fromDate' * If 'fromDate' and 'fromBlock' are provided, 'fromBlock' will be used. 
    to_date = 'to_date_example' # str | The ending date (format in seconds or datestring accepted by momentjs) * Provide the param 'toBlock' or 'toDate' * If 'toDate' and 'toBlock' are provided, 'toBlock' will be used. 
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The number of results to return (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page) (optional)

    try:
        # Get OHLCV by pair address
        api_response = api_instance.get_pair_candlesticks(address, timeframe, currency, from_date, to_date, chain=chain, limit=limit, cursor=cursor)
        print("The response of TokenApi->get_pair_candlesticks:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_pair_candlesticks: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The pair address | 
 **timeframe** | **str**| The timeframe | [default to 1h]
 **currency** | **str**| The currency | [default to usd]
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;fromBlock&#39; or &#39;fromDate&#39; * If &#39;fromDate&#39; and &#39;fromBlock&#39; are provided, &#39;fromBlock&#39; will be used.  | 
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;toBlock&#39; or &#39;toDate&#39; * If &#39;toDate&#39; and &#39;toBlock&#39; are provided, &#39;toBlock&#39; will be used.  | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The number of results to return | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page) | [optional] 

### Return type

[**CandleSticksResponse**](CandleSticksResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the OHLCV data. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_pair_stats**
> PairStatsResponse get_pair_stats(address, chain=chain)

Get pair stats

Get the pair stats by using pair address

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.pair_stats_response import PairStatsResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = 'address_example' # str | The pair address
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get pair stats
        api_response = api_instance.get_pair_stats(address, chain=chain)
        print("The response of TokenApi->get_pair_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_pair_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The pair address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**PairStatsResponse**](PairStatsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the pair stats. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_snipers_by_pair_address**
> GetSnipersResponse get_snipers_by_pair_address(address, chain=chain, blocks_after_creation=blocks_after_creation)

Get snipers by pair address.

Get all snipers

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_snipers_response import GetSnipersResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The pair address token-transactions are to be retrieved for.
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    blocks_after_creation = 3 # int | Number of blocks after the creation  (optional) (default to 3)

    try:
        # Get snipers by pair address.
        api_response = api_instance.get_snipers_by_pair_address(address, chain=chain, blocks_after_creation=blocks_after_creation)
        print("The response of TokenApi->get_snipers_by_pair_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_snipers_by_pair_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The pair address token-transactions are to be retrieved for. | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **blocks_after_creation** | **int**| Number of blocks after the creation  | [optional] [default to 3]

### Return type

[**GetSnipersResponse**](GetSnipersResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns snipers by pair address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_pair_address**
> GetSwapsByPairAddressResponse get_swaps_by_pair_address(address, chain=chain, cursor=cursor, limit=limit, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, order=order, transaction_types=transaction_types)

Get swap transactions by pair address.

Get all swap related transactions (buy, sell, add liquidity & remove liquidity)

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_swaps_by_pair_address_response import GetSwapsByPairAddressResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The pair address token-transactions are to be retrieved for.
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    from_block = 56 # int | The minimum block number from which to get the token transactions * Provide the param 'fromBlock' or 'fromDate' * If 'fromDate' and 'fromBlock' are provided, 'fromBlock' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the token transactions from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'fromBlock' or 'fromDate' * If 'fromDate' and 'fromBlock' are provided, 'fromBlock' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'toBlock' or 'toDate' * If 'toDate' and 'toBlock' are provided, 'toBlock' will be used.  (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    transaction_types = 'transaction_types_example' # str | Array of transaction types. Allowed values are 'buy', 'sell', 'addLiquidity', 'removeLiquidity'. (optional)

    try:
        # Get swap transactions by pair address.
        api_response = api_instance.get_swaps_by_pair_address(address, chain=chain, cursor=cursor, limit=limit, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, order=order, transaction_types=transaction_types)
        print("The response of TokenApi->get_swaps_by_pair_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_swaps_by_pair_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The pair address token-transactions are to be retrieved for. | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **from_block** | **int**| The minimum block number from which to get the token transactions * Provide the param &#39;fromBlock&#39; or &#39;fromDate&#39; * If &#39;fromDate&#39; and &#39;fromBlock&#39; are provided, &#39;fromBlock&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the token transactions from | [optional] 
 **from_date** | **str**| The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;fromBlock&#39; or &#39;fromDate&#39; * If &#39;fromDate&#39; and &#39;fromBlock&#39; are provided, &#39;fromBlock&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;toBlock&#39; or &#39;toDate&#39; * If &#39;toDate&#39; and &#39;toBlock&#39; are provided, &#39;toBlock&#39; will be used.  | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **transaction_types** | **str**| Array of transaction types. Allowed values are &#39;buy&#39;, &#39;sell&#39;, &#39;addLiquidity&#39;, &#39;removeLiquidity&#39;. | [optional] 

### Return type

[**GetSwapsByPairAddressResponse**](GetSwapsByPairAddressResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns swap transactions by pair address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_token_address**
> GetSwapsByWalletAddressResponse get_swaps_by_token_address(address, chain=chain, cursor=cursor, limit=limit, order=order, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, transaction_types=transaction_types)

Get swap transactions by token address.

Get all swap related transactions (buy, sell)

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_swaps_by_wallet_address_response import GetSwapsByWalletAddressResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The token address to get transaction for
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    from_block = 56 # int | The minimum block number from which to get the token transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the token transactions from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    transaction_types = 'transaction_types_example' # str | Array of transaction types. Allowed values are 'buy', 'sell'. (optional)

    try:
        # Get swap transactions by token address.
        api_response = api_instance.get_swaps_by_token_address(address, chain=chain, cursor=cursor, limit=limit, order=order, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, transaction_types=transaction_types)
        print("The response of TokenApi->get_swaps_by_token_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_swaps_by_token_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The token address to get transaction for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **from_block** | **int**| The minimum block number from which to get the token transactions * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the token transactions from | [optional] 
 **from_date** | **str**| The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **transaction_types** | **str**| Array of transaction types. Allowed values are &#39;buy&#39;, &#39;sell&#39;. | [optional] 

### Return type

[**GetSwapsByWalletAddressResponse**](GetSwapsByWalletAddressResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns swap transactions by wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_holders**
> TokenHolderSummaryResult get_token_holders(token_address, chain=chain)

Get holders summary by token address.

Get token holder summary

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.token_holder_summary_result import TokenHolderSummaryResult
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
    api_instance = moralis_evm.TokenApi(api_client)
    token_address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The token address to get transaction for
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get holders summary by token address.
        api_response = api_instance.get_token_holders(token_address, chain=chain)
        print("The response of TokenApi->get_token_holders:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_holders: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The token address to get transaction for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**TokenHolderSummaryResult**](TokenHolderSummaryResult.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token holder summary result |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_metadata**
> List[Erc20Metadata] get_token_metadata(addresses, chain=chain)

Get ERC20 token metadata by contract

Get the metadata for a given token contract address (name, symbol, decimals, logo).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_metadata import Erc20Metadata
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
    api_instance = moralis_evm.TokenApi(api_client)
    addresses = ['addresses_example'] # List[str] | The addresses to get metadata for
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get ERC20 token metadata by contract
        api_response = api_instance.get_token_metadata(addresses, chain=chain)
        print("The response of TokenApi->get_token_metadata:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_metadata: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **addresses** | [**List[str]**](str.md)| The addresses to get metadata for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[Erc20Metadata]**](Erc20Metadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Get the metadata for a given ERC20 token contract address (name, symbol, decimals, logo). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_metadata_by_symbol**
> List[Erc20Metadata] get_token_metadata_by_symbol(symbols, chain=chain)

Get ERC20 token metadata by symbols

Get the metadata for a list of token symbols (name, symbol, decimals, logo).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_metadata import Erc20Metadata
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
    api_instance = moralis_evm.TokenApi(api_client)
    symbols = ['symbols_example'] # List[str] | The symbols to get metadata for
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get ERC20 token metadata by symbols
        api_response = api_instance.get_token_metadata_by_symbol(symbols, chain=chain)
        print("The response of TokenApi->get_token_metadata_by_symbol:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_metadata_by_symbol: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **symbols** | [**List[str]**](str.md)| The symbols to get metadata for | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[Erc20Metadata]**](Erc20Metadata.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns metadata for a given token contract address (name, symbol, decimals, logo). |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_owners**
> Erc20TokenOwnerCollection get_token_owners(token_address, chain=chain, limit=limit, cursor=cursor, order=order)

Get ERC20 token owners by contract

Identify the major holders of an ERC20 token and understand their ownership percentages

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_owner_collection import Erc20TokenOwnerCollection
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
    api_instance = moralis_evm.TokenApi(api_client)
    token_address = '0x7d1afa7b718fb893db30a3abc0cfc608aacfebb0' # str | The address of the token contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The desired page size of the result. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)

    try:
        # Get ERC20 token owners by contract
        api_response = api_instance.get_token_owners(token_address, chain=chain, limit=limit, cursor=cursor, order=order)
        print("The response of TokenApi->get_token_owners:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_owners: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The address of the token contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]

### Return type

[**Erc20TokenOwnerCollection**](Erc20TokenOwnerCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of owners of an ERC20 token |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_pairs**
> TokenSupportedPairsResponse get_token_pairs(token_address, chain, limit=limit, cursor=cursor)

Get token pairs by address

Get the supported pairs for a specific token address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.token_supported_pairs_response import TokenSupportedPairsResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    token_address = 'token_address_example' # str | The address of the token
    chain = eth # ChainList | The chain to query (default to eth)
    limit = 56 # int | The number of results to return (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page) (optional)

    try:
        # Get token pairs by address
        api_response = api_instance.get_token_pairs(token_address, chain, limit=limit, cursor=cursor)
        print("The response of TokenApi->get_token_pairs:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_pairs: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **token_address** | **str**| The address of the token | 
 **chain** | [**ChainList**](.md)| The chain to query | [default to eth]
 **limit** | **int**| The number of results to return | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page) | [optional] 

### Return type

[**TokenSupportedPairsResponse**](TokenSupportedPairsResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the supported pairs for the token. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_price**
> Erc20Price get_token_price(address, chain=chain, exchange=exchange, to_block=to_block, include=include, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)

Get ERC20 token price

Get the token price denominated in the blockchain's native token and USD.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_price import Erc20Price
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = '0x7d1afa7b718fb893db30a3abc0cfc608aacfebb0' # str | The address of the token contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    exchange = 'exchange_example' # str | The factory name or address of the token exchange (optional)
    to_block = 56 # int | The block number from which the token price should be checked (optional)
    include =  # str | If the result should contain the 24hr percent change (optional) (default to )
    max_token_inactivity = 3.4 # float | Exclude tokens inactive for more than the given amount of days (optional)
    min_pair_side_liquidity_usd = 3.4 # float | Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. (optional)

    try:
        # Get ERC20 token price
        api_response = api_instance.get_token_price(address, chain=chain, exchange=exchange, to_block=to_block, include=include, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)
        print("The response of TokenApi->get_token_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the token contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **exchange** | **str**| The factory name or address of the token exchange | [optional] 
 **to_block** | **int**| The block number from which the token price should be checked | [optional] 
 **include** | **str**| If the result should contain the 24hr percent change | [optional] [default to ]
 **max_token_inactivity** | **float**| Exclude tokens inactive for more than the given amount of days | [optional] 
 **min_pair_side_liquidity_usd** | **float**| Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. | [optional] 

### Return type

[**Erc20Price**](Erc20Price.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the price denominated in the blockchain&#39;s native token and USD for a given token contract address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_token_stats**
> Erc20TokenStat get_token_stats(address, chain=chain)

Get the erc20 token stats

Get the stats for a erc20 token

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_stat import Erc20TokenStat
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = 'address_example' # str | The address of the erc20 token
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the erc20 token stats
        api_response = api_instance.get_token_stats(address, chain=chain)
        print("The response of TokenApi->get_token_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the erc20 token | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**Erc20TokenStat**](Erc20TokenStat.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the stats for the erc20 token. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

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
    api_instance = moralis_evm.TokenApi(api_client)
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
        print("The response of TokenApi->get_token_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_token_transfers: %s\n" % e)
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

# **get_top_profitable_wallet_per_token**
> WalletTopProfitableWalletPerTokenResponse get_top_profitable_wallet_per_token(address, days=days, chain=chain)

Get Top Profitable Wallets for a Token

Retrieves a list of the top profitable wallets for a specific ERC20 token.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.wallet_top_profitable_wallet_per_token_response import WalletTopProfitableWalletPerTokenResponse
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = 'address_example' # str | The ERC20 token address.
    days = 'days_example' # str | Timeframe in days for which profitability is calculated, Options include 'all', '7', '30' default is 'all'. (optional)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)

    try:
        # Get Top Profitable Wallets for a Token
        api_response = api_instance.get_top_profitable_wallet_per_token(address, days=days, chain=chain)
        print("The response of TokenApi->get_top_profitable_wallet_per_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_top_profitable_wallet_per_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The ERC20 token address. | 
 **days** | **str**| Timeframe in days for which profitability is calculated, Options include &#39;all&#39;, &#39;7&#39;, &#39;30&#39; default is &#39;all&#39;. | [optional] 
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 

### Return type

[**WalletTopProfitableWalletPerTokenResponse**](WalletTopProfitableWalletPerTokenResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response with top profitable wallets. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_token_balances**
> List[Erc20TokenBalance] get_wallet_token_balances(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam)

Get ERC20 token balance by wallet

Get token balances for a specific wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_balance import Erc20TokenBalance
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
    api_instance = moralis_evm.TokenApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address from which token balances will be checked
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 3.4 # float | The block number up to which the balances will be checked. (optional)
    token_addresses = ['token_addresses_example'] # List[str] | The addresses to get balances for (optional) (optional)
    exclude_spam = True # bool | Exclude spam tokens from the result (optional) (default to True)

    try:
        # Get ERC20 token balance by wallet
        api_response = api_instance.get_wallet_token_balances(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam)
        print("The response of TokenApi->get_wallet_token_balances:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_wallet_token_balances: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address from which token balances will be checked | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **float**| The block number up to which the balances will be checked. | [optional] 
 **token_addresses** | [**List[str]**](str.md)| The addresses to get balances for (optional) | [optional] 
 **exclude_spam** | **bool**| Exclude spam tokens from the result | [optional] [default to True]

### Return type

[**List[Erc20TokenBalance]**](Erc20TokenBalance.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token balances for a specific address |  -  |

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
    api_instance = moralis_evm.TokenApi(api_client)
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
        print("The response of TokenApi->get_wallet_token_transfers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->get_wallet_token_transfers: %s\n" % e)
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

# **search_tokens**
> SearchTokens200Response search_tokens(chains=chains, query=query, limit=limit)

Search for tokens based on contract address, token name or token symbol. Premium endpoint available as an add-on. Please contact support for access details.

Search for tokens based on contract address, token name or token symbol. Premium endpoint available as an add-on. Please contact support for access details.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.search_tokens200_response import SearchTokens200Response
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
    api_instance = moralis_evm.TokenApi(api_client)
    chains = 'chains_example' # str | The chains to query (optional)
    query = 'query_example' # str | The query to search (optional)
    limit = 3.4 # float | The desired page size of the result. (optional)

    try:
        # Search for tokens based on contract address, token name or token symbol. Premium endpoint available as an add-on. Please contact support for access details.
        api_response = api_instance.search_tokens(chains=chains, query=query, limit=limit)
        print("The response of TokenApi->search_tokens:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TokenApi->search_tokens: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **chains** | **str**| The chains to query | [optional] 
 **query** | **str**| The query to search | [optional] 
 **limit** | **float**| The desired page size of the result. | [optional] 

### Return type

[**SearchTokens200Response**](SearchTokens200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the search results |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

