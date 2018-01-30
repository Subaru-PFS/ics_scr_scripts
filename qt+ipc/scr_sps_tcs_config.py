import argparse
import yaml

__all__ = ['config']

parser = argparse.ArgumentParser()
parser.add_argument('--config-file', metavar='<config_file>', default='system.yaml')
args, _ = parser.parse_known_args()
config = yaml.load(open(args.config_file, 'r'), Loader=yaml.CLoader)

if __name__ == '__main__':

    print(yaml.dump(config, Dumper=yaml.CDumper))
