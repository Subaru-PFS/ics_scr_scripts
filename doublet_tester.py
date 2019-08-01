#!/usr/bin/python3

from argparse import ArgumentParser
from datetime import datetime, timedelta
from time import sleep
from smc_hrz_ipc import HRZIPC, HRZCommand, HRZCommandId


def wait(until):

    while True:
        now = datetime.now()
        remaining = (until - now).total_seconds()
        if remaining <= 0.0:
            print(now)
            return
        sleep(remaining / 2.0)


def main():

    parser = ArgumentParser()
    parser.add_argument('--step', metavar='<step>', type=float, default=3.0)
    parser.add_argument('--duration', metavar='<duration>', type=float, default=900)
    parser.add_argument('--before', metavar='<before>', type=float, default=900)
    parser.add_argument('--after', metavar='<after>', type=float, default=900)
    parser.add_argument('--start', metavar='<start>')
    args, _ = parser.parse_known_args()
    step = args.step
    duration = args.duration
    before = args.before
    after = args.after
    hour, minute = [int(x) for x in args.start.split(':')]
    epoch = datetime.now().replace(hour=hour, minute=minute, second=0, microsecond=0)
    smc = HRZIPC('smc2')
    setpoint = 1e-1 * smc.ref_data().registers[11]
    print('start {} C'.format(setpoint))
    wait(epoch)
    print('before {} s'.format(before))
    epoch += timedelta(seconds=before)
    wait(epoch)
    setpoint += step
    print('bump {} C'.format(setpoint))
    smc.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * setpoint)), 0)
    epoch += timedelta(seconds=duration)
    wait(epoch)
    setpoint -= 2 * step
    print('bump {} C'.format(setpoint))
    smc.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * setpoint)), 0)
    epoch += timedelta(seconds=duration)
    wait(epoch)
    setpoint += step
    print('bump {} C'.format(setpoint))
    smc.enqueue_command(HRZCommand(HRZCommandId.SET_TEMPERATURE, round(1e1 * setpoint)), 0)
    epoch += timedelta(seconds=duration)
    wait(epoch)
    print('after {} s'.format(after))
    epoch += timedelta(seconds=after)
    wait(epoch)
    print('end')


if __name__ == '__main__':

    main()
