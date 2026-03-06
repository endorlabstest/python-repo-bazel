import yaml


def parse_config(yaml_string):
    return yaml.load(yaml_string, Loader=yaml.FullLoader)


def config_summary(yaml_string):
    data = parse_config(yaml_string)
    return f"Config keys: {', '.join(data.keys())}"
