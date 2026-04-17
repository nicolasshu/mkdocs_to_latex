import yaml

import yaml
from yaml.loader import SafeLoader

class MkDocsStringLoader(SafeLoader):
    pass


def _force_string(loader, node):
    """
    Convert ANY YAML node (including tagged ones) into a string.
    """
    # Scalars (normal values)
    if isinstance(node, yaml.ScalarNode):
        return str(node.value)

    # Lists
    if isinstance(node, yaml.SequenceNode):
        return [str(loader.construct_object(item)) for item in node.value]

    # Dicts
    if isinstance(node, yaml.MappingNode):
        return {
            str(loader.construct_object(k)): str(loader.construct_object(v))
            for k, v in node.value
        }

    return str(node)


# Catch ALL tags, including full URIs like:
# tag:yaml.org,2002:python/name:...
MkDocsStringLoader.add_constructor(None, _force_string)


def load_mkdocs_config(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = yaml.load(f, Loader=MkDocsStringLoader)

    if not isinstance(data, dict):
        return []

    return data
