def calculate_parameters(layers: list[dict]) -> int:
    """
    Calculate the total number of trainable parameters in a neural network.

    Args:
        layers: List of dictionaries, each describing a layer.

    Returns:
        Total number of trainable parameters (int).
    """
    answer = 0
    for dic in layers:
        if dic['type'] == 'dense':
            answer += dic['input_size'] * dic['output_size']
            if dic.get('bias', True) == True:
                answer += dic['output_size']
        else:
            answer += (dic['kernel_size']**2 ) * dic['out_channels'] * dic['in_channels']
            if dic.get('bias', True) == True:
                answer += dic['out_channels']
    return answer
