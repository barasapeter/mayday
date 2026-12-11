def generate_unknown_components():
    """
    Generate all 1,000 possible three-digit unknown components.

    Each component has:
        status: "Not used" or "Used"
        state: None, "Valid" or "Invalid"

    All components initially have:
        status = "Not used"
        state = None

    Returns:
        dict: Dictionary containing all 1,000 components.

    Example:
        components = generate_unknown_components()

        components["403"] returns:
        {
            "status": "Not used",
            "state": None
        }
    """
    return {
        f"{number:03d}": {
            "status": "Not used",
            "state": None
        }
        for number in range(1000)
    }


def mark_component_used(components, component):
    """
    Mark a component as Used.

    Args:
        components (dict): The component dictionary.
        component (str): Three-digit component.

    Returns:
        dict: Updated component record.

    Example:
        mark_component_used(components, "403")

        Result:
        {
            "status": "Used",
            "state": None
        }
    """
    if component not in components:
        raise ValueError("Component does not exist")

    components[component]["status"] = "Used"
    return components[component]


def set_component_state(components, component, state):
    """
    Assign a Valid or Invalid state to a used component.

    Args:
        components (dict): The component dictionary.
        component (str): Three-digit component.
        state (str): "Valid" or "Invalid".

    Returns:
        dict: Updated component record.

    Raises:
        ValueError: If the component does not exist, has not been
                    marked Used, or the state is invalid.

    Examples:
        set_component_state(components, "403", "Valid")
        set_component_state(components, "048", "Invalid")
    """
    if component not in components:
        raise ValueError("Component does not exist")

    if components[component]["status"] != "Used":
        raise ValueError("Component must be marked Used first")

    if state not in ("Valid", "Invalid"):
        raise ValueError("State must be 'Valid' or 'Invalid'")

    components[component]["state"] = state
    return components[component]


def get_component(components, component):
    """
    Retrieve the complete record of a component.

    Example:
        get_component(components, "403")

        Returns:
        {
            "status": "Used",
            "state": "Valid"
        }
    """
    if component not in components:
        raise ValueError("Component does not exist")

    return components[component]


def get_component_state(components, component):
    """
    Retrieve only the state marker of a component.

    Example:
        get_component_state(components, "403")

        Returns: "Valid"
    """
    return get_component(components, component)["state"]


if __name__ == "__main__":
    import pprint
    pprint.pprint(generate_unknown_components())

    # example usage
    """
    components = generate_unknown_components()
    
    mark_component_used(components, "403")
    set_component_state(components, "403", "Valid")

    mark_component_used(components, "048")
    set_component_state(components, "048", "Invalid")

    print(get_component("403"))
    print(get_component_state(components, "403"))
    print(get_component(components, "048"))
    """
    