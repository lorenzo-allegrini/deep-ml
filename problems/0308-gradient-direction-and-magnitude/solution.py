import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
    """
    Calculate the magnitude and direction of a gradient vector.
    
    Args:
        gradient: A list representing the gradient vector
    
    Returns:
        Dictionary containing:
        - magnitude: The L2 norm of the gradient
        - direction: Unit vector in direction of steepest ascent
        - descent_direction: Unit vector in direction of steepest descent

    """
    output = {}
    squares = 0
    for val in gradient:
        squares += val**2
    
    output['magnitude'] = np.sqrt(squares)

    direction = []
    if output['magnitude'] != 0:
        for val in gradient:
            direction.append(val / output['magnitude'])
    else:
        for _ in range(len(gradient)):
            direction.append(0)
    
    output['direction'] = direction
    output['descent_direction'] = [-direction[i] for i in range(len(gradient))]
    return output
    
    