from web3 import Web3
from eth_account import Account

w3 = Web3(Web3.HTTPProvider("https://mainnet.infura.io/v3/YOUR_INFURA_PROJECT_ID"))

private_key = "0xYourPrivateKey"
account = Account.from_key(private_key)

tx = {
    'nonce': w3.eth.get_transaction_count(account.address),
    'to': '0xRecipientAddress',
    'value': w3.to_wei(0.01, 'ether'),
    'gas': 21000,
    'gasPrice': w3.to_wei('50', 'gwei'),
    'chainId': 1  # Mainnet
}

signed_tx = account.sign_transaction(tx)
print(f"Signed raw transaction: {signed_tx.raw_transaction.hex()}")
