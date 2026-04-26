from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

client = Client(
    os.getenv("sz2bai9ap0d4DKWNHAq4h4KpnbJJ7OI8FOZNFSXX11XtatRiygEq0ixgWH5tmEU5"),
    os.getenv("ApCglt8JFCil6k1G6stJCmhA0EjyP7nEsGjTtQkkETIAOcgwBzvZf2p9bwNPktph")
)

client.FUTURES_URL = "https://testnet.binancefuture.com"

print(client.futures_account())
