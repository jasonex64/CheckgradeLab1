class SimpleCipher:
    """A simple reversible cipher for lab purposes only.

    This is intentionally simple because the assignment asks for reversible
    encryption rather than secure password hashing.
    """

    SHIFT = 4

    @classmethod
    def encrypt(cls, plain_text):
        if plain_text is None:
            raise ValueError("Password cannot be None.")

        reversed_text = plain_text[::-1]
        shifted_text = "".join(chr(ord(character) + cls.SHIFT) for character in reversed_text)
        return shifted_text.encode("utf-8").hex()

    @classmethod
    def decrypt(cls, encrypted_text):
        if encrypted_text is None:
            raise ValueError("Encrypted password cannot be None.")

        shifted_text = bytes.fromhex(encrypted_text).decode("utf-8")
        reversed_text = "".join(chr(ord(character) - cls.SHIFT) for character in shifted_text)
        return reversed_text[::-1]
