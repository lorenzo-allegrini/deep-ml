import numpy as np
def find_treasure(start_x: float) -> float:
    """
    Find the x-coordinate where f(x) = x^4 - 3x^3 + 2 is minimized.

  Returns:
        float: The x-coordinate of the minimum point.
    """
    deriv = [4, -9, 0, 0]
    a,b,c = np.roots(deriv)
    non_zero_root = max(a,b,c)
    return non_zero_root
  