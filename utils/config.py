import configparser
import os


class ConfigReader:

    @staticmethod
    def read_config(section, key):
        root_dir = os.path.join(os.path.dirname(__file__), '../SauceDemoProject')

        config = configparser.ConfigParser()
        config.read(root_dir + '/config.ini')

        # Check that the Section & key exists
        if config.has_section(section) and config.has_option(section, key):
            return config[section][key]
        else:
            raise KeyError(f"Section '{section}' or key '{key}' not found in config.ini")