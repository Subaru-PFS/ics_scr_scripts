__all__ = ['config']

import argparse
import ruamel.yaml
import munch

parser = argparse.ArgumentParser()
parser.add_argument('--config-file', metavar='<config_file>', default='telemetry_config.yml')
args, _ = parser.parse_known_args()
config = munch.munchify(ruamel.yaml.YAML().load(open(args.config_file, 'r')))

if __name__ == '__main__':

    import sys
    ruamel.yaml.YAML().dump(munch.unmunchify(config), sys.stdout)
