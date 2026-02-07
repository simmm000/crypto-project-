from cryptography.hazmat.primitives.asymmetric import rsa

private_key = None
public_key = None

def generate_keys():
    global private_key, public_key

    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048
    )
    public_key = private_key.public_key()

    return private_key, public_key

def get_private_key():
    return private_key

def get_public_key():
    return public_key
