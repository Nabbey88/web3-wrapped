import re


def identify_address_type(address):
    """
    Identifies whether a given string is an EVM address or a Solana address.

    Args:
        address (str): The string to identify.

    Returns:
        str: 'EVM' if the address is an Ethereum-compatible address,
             'Solana' if it is a Solana address,
             'Invalid' if neither.
    """
    # Check for EVM address
    evm_pattern = r"^0x[a-fA-F0-9]{40}$"
    if re.match(evm_pattern, address):
        return "EVM"

    # Check for Solana address (Base58 encoded, usually 32-44 characters)
    solana_pattern = r"^[123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz]{32,44}$"
    if re.match(solana_pattern, address):
        return "Solana"

    # If neither, return Invalid
    return "Invalid"
