__all__ = ['config']

import argparse
import ruamel_yaml
import munch

parser = argparse.ArgumentParser()
parser.add_argument('--config-file', metavar='<config_file>', default='system.yaml')
args, _ = parser.parse_known_args()
config = munch.munchify(ruamel_yaml.YAML().load(open(args.config_file, 'r')))

if __name__ == '__main__':

    import sys
    ruamel_yaml.YAML().dump(munch.unmunchify(config), sys.stdout)
