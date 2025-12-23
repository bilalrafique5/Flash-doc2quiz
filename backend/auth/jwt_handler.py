from .auth_utils import decode_access_token

def get_current_user(token: str):
    payload=decode_access_token(token)
    if payload:
        return payload.get("sub")
    return None


