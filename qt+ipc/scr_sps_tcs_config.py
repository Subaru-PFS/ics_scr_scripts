__all__ = ['config']


class AttrDict(dict):

    def __getattr__(self, key):

        value = self[key]
        if isinstance(value, dict):
            value = AttrDict(value)
        return value


import argparse
import yaml

parser = argparse.ArgumentParser()
parser.add_argument('--config-file', metavar='<config_file>', default='system.yaml')
args, _ = parser.parse_known_args()
_config = yaml.load(open(args.config_file, 'r'), Loader=yaml.CLoader)

config = AttrDict(_config)

if __name__ == '__main__':

    print(yaml.dump(_config, Dumper=yaml.CDumper))
