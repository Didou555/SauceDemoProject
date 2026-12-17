import configparser
import os


class ConfigReader:

    @staticmethod
    def read_config(section, key):
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        config_path = os.path.join(root_dir, 'config.ini')

        config = configparser.ConfigParser()
        if not config.read(config_path):
            raise FileNotFoundError(f"config.ini not found at {config_path}")

        # Check that the Section & key exists
        if config.has_section(section) and config.has_option(section, key):
            return config[section][key]
        else:
            raise KeyError(f"Section '{section}' or key '{key}' not found in config.ini")