__all__ = ['config']

import argparse
import yaml
import munch

parser = argparse.ArgumentParser()
parser.add_argument('--config-file', metavar='<config_file>', default='system.yaml')
args, _ = parser.parse_known_args()
config = munch.munchify(yaml.load(open(args.config_file, 'r'), Loader=yaml.CLoader))

if __name__ == '__main__':

    print(yaml.dump(munch.unmunchify(config), Dumper=yaml.CDumper))
