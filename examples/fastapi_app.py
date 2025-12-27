from decube_auth import AuthClient

auth = AuthClient(api_key="keygoeshere")

tokens = auth.signup("fdb@b.com", "cbdf123")
print(tokens)

tokens = auth.login("omkar@auravita.com", "omkar123")
print(tokens)

tokens = auth.refresh(tokens["refresh_token"])
print(tokens)
