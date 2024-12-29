# moralis_evm.GetMarketDataApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_multiple_token_prices**](GetMarketDataApi.md#get_multiple_token_prices) | **POST** /erc20/prices | Get Multiple ERC20 token prices
[**get_nft_contract_sale_prices**](GetMarketDataApi.md#get_nft_contract_sale_prices) | **GET** /nft/{address}/price | Get NFT sold price by collection
[**get_nft_sale_prices**](GetMarketDataApi.md#get_nft_sale_prices) | **GET** /nft/{address}/{token_id}/price | Get NFT sold price by token
[**get_nft_trades**](GetMarketDataApi.md#get_nft_trades) | **GET** /nft/{address}/trades | Get NFT trades by collection
[**get_nft_trades_by_token**](GetMarketDataApi.md#get_nft_trades_by_token) | **GET** /nft/{address}/{token_id}/trades | Get NFT trades by token
[**get_nft_trades_by_wallet**](GetMarketDataApi.md#get_nft_trades_by_wallet) | **GET** /wallets/{address}/nfts/trades | Get NFT trades by wallet address
[**get_nft_traits_by_collection**](GetMarketDataApi.md#get_nft_traits_by_collection) | **GET** /nft/{address}/traits | Get NFT traits by collection
[**get_nft_traits_by_collection_paginate**](GetMarketDataApi.md#get_nft_traits_by_collection_paginate) | **GET** /nft/{address}/traits/paginate | Get NFT traits by collection paginate
[**get_nftby_contract_traits**](GetMarketDataApi.md#get_nftby_contract_traits) | **POST** /nft/{address}/nfts-by-traits | Get NFTs by traits
[**get_token_price**](GetMarketDataApi.md#get_token_price) | **GET** /erc20/{address}/price | Get ERC20 token price
[**resync_nft_rarity**](GetMarketDataApi.md#resync_nft_rarity) | **GET** /nft/{address}/traits/resync | Resync NFT Trait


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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    get_multiple_token_prices_dto = moralis_evm.GetMultipleTokenPricesDto() # GetMultipleTokenPricesDto | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    include =  # str | If the result should contain the 24hr percent change (optional) (default to )
    max_token_inactivity = 3.4 # float | Exclude tokens inactive for more than the given amount of days (optional)
    min_pair_side_liquidity_usd = 3.4 # float | Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. (optional)

    try:
        # Get Multiple ERC20 token prices
        api_response = api_instance.get_multiple_token_prices(get_multiple_token_prices_dto, chain=chain, include=include, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)
        print("The response of GetMarketDataApi->get_multiple_token_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_multiple_token_prices: %s\n" % e)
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

# **get_nft_contract_sale_prices**
> SoldPrice get_nft_contract_sale_prices(address, chain=chain, days=days)

Get NFT sold price by collection

Get the sold price for an NFT contract for the last x days (only trades paid in ETH).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.sold_price import SoldPrice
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D' # str | The address of the NFT collection
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    days = 56 # int | The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  (optional)

    try:
        # Get NFT sold price by collection
        api_response = api_instance.get_nft_contract_sale_prices(address, chain=chain, days=days)
        print("The response of GetMarketDataApi->get_nft_contract_sale_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_contract_sale_prices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT collection | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **days** | **int**| The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  | [optional] 

### Return type

[**SoldPrice**](SoldPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the sold price details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_sale_prices**
> SoldPrice get_nft_sale_prices(address, token_id, chain=chain, days=days)

Get NFT sold price by token

Get the sold price for an NFT token for the last x days (only trades paid in ETH).

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.sold_price import SoldPrice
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D' # str | The address of the NFT collection
    token_id = 'token_id_example' # str | The token id of the NFT collection
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    days = 56 # int | The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  (optional)

    try:
        # Get NFT sold price by token
        api_response = api_instance.get_nft_sale_prices(address, token_id, chain=chain, days=days)
        print("The response of GetMarketDataApi->get_nft_sale_prices:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_sale_prices: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT collection | 
 **token_id** | **str**| The token id of the NFT collection | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **days** | **int**| The number of days to look back to find the lowest price If not provided 7 days will be the default and 365 is the maximum  | [optional] 

### Return type

[**SoldPrice**](SoldPrice.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the sold price details |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_trades**
> TradeCollection get_nft_trades(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, marketplace=marketplace, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by collection

Get trades of NFTs for a given contract with the ability to filter by marketplace.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    marketplace = opensea # str | Marketplace from which to get the trades. See [supported Marketplaces](https://docs.moralis.io/web3-data-api/evm/nft-marketplaces). (optional) (default to opensea)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by collection
        api_response = api_instance.get_nft_trades(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, marketplace=marketplace, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of GetMarketDataApi->get_nft_trades:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_trades: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **marketplace** | **str**| Marketplace from which to get the trades. See [supported Marketplaces](https://docs.moralis.io/web3-data-api/evm/nft-marketplaces). | [optional] [default to opensea]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_trades_by_token**
> TradeCollection get_nft_trades_by_token(address, token_id, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by token

Get trades of NFTs for a given contract and token ID.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    token_id = '123' # str | The token ID of the NFT contract
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by token
        api_response = api_instance.get_nft_trades_by_token(address, token_id, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of GetMarketDataApi->get_nft_trades_by_token:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_trades_by_token: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **token_id** | **str**| The token ID of the NFT contract | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_trades_by_wallet**
> TradeCollection get_nft_trades_by_wallet(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)

Get NFT trades by wallet address

Get trades of NFTs for a given wallet.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.nft_trades_chain_list import NftTradesChainList
from moralis_evm.models.trade_collection import TradeCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The owner wallet address
    chain = eth # NftTradesChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transfers * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the trades from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    nft_metadata = False # bool | Include the NFT Metadata of the NFT Token (optional) (default to False)

    try:
        # Get NFT trades by wallet address
        api_response = api_instance.get_nft_trades_by_wallet(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, nft_metadata=nft_metadata)
        print("The response of GetMarketDataApi->get_nft_trades_by_wallet:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_trades_by_wallet: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The owner wallet address | 
 **chain** | [**NftTradesChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transfers * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the trades from | [optional] 
 **from_date** | **str**| The start date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the transfers (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **nft_metadata** | **bool**| Include the NFT Metadata of the NFT Token | [optional] [default to False]

### Return type

[**TradeCollection**](TradeCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the trades |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_traits_by_collection**
> GroupedTraitCollection get_nft_traits_by_collection(address, chain=chain)

Get NFT traits by collection

Get traits of NFTs for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.grouped_trait_collection import GroupedTraitCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get NFT traits by collection
        api_response = api_instance.get_nft_traits_by_collection(address, chain=chain)
        print("The response of GetMarketDataApi->get_nft_traits_by_collection:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_traits_by_collection: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**GroupedTraitCollection**](GroupedTraitCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the traits |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nft_traits_by_collection_paginate**
> TraitCollection get_nft_traits_by_collection_paginate(address, chain=chain, cursor=cursor, limit=limit, order=order)

Get NFT traits by collection paginate

Get traits of NFTs for a given contract with pagination.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.order_list import OrderList
from moralis_evm.models.trait_collection import TraitCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)

    try:
        # Get NFT traits by collection paginate
        api_response = api_instance.get_nft_traits_by_collection_paginate(address, chain=chain, cursor=cursor, limit=limit, order=order)
        print("The response of GetMarketDataApi->get_nft_traits_by_collection_paginate:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nft_traits_by_collection_paginate: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]

### Return type

[**TraitCollection**](TraitCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the traits |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nftby_contract_traits**
> NftCollection get_nftby_contract_traits(address, get_nftby_contract_traits_request, chain=chain, limit=limit, cursor=cursor, format=format, normalize_metadata=normalize_metadata, media_items=media_items)

Get NFTs by traits

Get NFTs by traits for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_nftby_contract_traits_request import GetNFTByContractTraitsRequest
from moralis_evm.models.nft_collection import NftCollection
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    get_nftby_contract_traits_request = moralis_evm.GetNFTByContractTraitsRequest() # GetNFTByContractTraitsRequest | Body
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 100 # int | The desired page size of the result. (optional) (default to 100)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    format = decimal # str | The format of the token ID (optional) (default to decimal)
    normalize_metadata = False # bool | Should normalized metadata be returned? (optional) (default to False)
    media_items = False # bool | Should preview media data be returned? (optional) (default to False)

    try:
        # Get NFTs by traits
        api_response = api_instance.get_nftby_contract_traits(address, get_nftby_contract_traits_request, chain=chain, limit=limit, cursor=cursor, format=format, normalize_metadata=normalize_metadata, media_items=media_items)
        print("The response of GetMarketDataApi->get_nftby_contract_traits:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_nftby_contract_traits: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **get_nftby_contract_traits_request** | [**GetNFTByContractTraitsRequest**](GetNFTByContractTraitsRequest.md)| Body | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] [default to 100]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **format** | **str**| The format of the token ID | [optional] [default to decimal]
 **normalize_metadata** | **bool**| Should normalized metadata be returned? | [optional] [default to False]
 **media_items** | **bool**| Should preview media data be returned? | [optional] [default to False]

### Return type

[**NftCollection**](NftCollection.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns a collection of NFTs |  -  |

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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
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
        print("The response of GetMarketDataApi->get_token_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->get_token_price: %s\n" % e)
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

# **resync_nft_rarity**
> MetadataResync resync_nft_rarity(address, chain=chain)

Resync NFT Trait

Resync the NFT Trait for a given contract.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.metadata_resync import MetadataResync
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
    api_instance = moralis_evm.GetMarketDataApi(api_client)
    address = '0x524cab2ec69124574082676e6f654a18df49a048' # str | The address of the NFT contract
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Resync NFT Trait
        api_response = api_instance.resync_nft_rarity(address, chain=chain)
        print("The response of GetMarketDataApi->resync_nft_rarity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetMarketDataApi->resync_nft_rarity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the NFT contract | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**MetadataResync**](MetadataResync.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | The resync request was received and will be executed. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

