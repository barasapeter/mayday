import random
import string

def generate_mpesa_code(length=10):
    """
    Generate a synthetic M-Pesa-style reference code.

    Args:
        length (int): Total code length, including the initial U.
                     Defaults to 10.

    Returns:
        str: A synthetic reference beginning with U.

    Examples:
        generate_sample_mpesa_code()
        Example output: U7K9P2M4QX

        generate_sample_mpesa_code(12)
        Example output: U8D3K9P2M4QX

    Format:
        U + randomly generated uppercase letters and digits.

    Note:
        These are test references, not genuine Safaricom
        transaction confirmation codes.
    """
    if length < 2:
        raise ValueError("Length must be at least 2")

    characters = string.ascii_uppercase + string.digits

    return "U" + "".join(
        random.choices(characters, k=length - 1)
    )

if __name__ == "__main__":
    # Example usage
    print(generate_mpesa_code())