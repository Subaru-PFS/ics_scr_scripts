import datetime
import subprocess
import threading
try:
    from __main__ import socketio
except ImportError:
    from app import socketio


class ProcessRelay(object):

    _dict = dict(
        keys1=('keys_34972a_34901a_ipc_server .* --device=keys1', ('/home/hiro/src/pfs-sbr-id/keys_34972a_34901a_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=keys1', '--command-file=/home/hiro/src/pfs-sbr-id/keys1.conf', '--log-file=/home/hiro/src/pfs-sbr-id/log/keys1.log', '--period=60')),
        keys2=('keys_34972a_34901a_ipc_server .* --device=keys2', ('/home/hiro/src/pfs-sbr-id/keys_34972a_34901a_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=keys2', '--command-file=/home/hiro/src/pfs-sbr-id/keys2.conf', '--log-file=/home/hiro/src/pfs-sbr-id/log/keys2.log', '--period=60')),
        keys3=('keys_34972a_34901a_ipc_server .* --device=keys3', ('/home/hiro/src/pfs-sbr-id/keys_34972a_34901a_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=keys3', '--command-file=/home/hiro/src/pfs-sbr-id/keys3.conf', '--log-file=/home/hiro/src/pfs-sbr-id/log/keys3.log', '--period=60')),
        etn1=('etn_pdu_ipc_server .* --device=etn1', ('/home/hiro/src/pfs-sbr-id/etn_pdu_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=etn1', '--log-file=/home/hiro/src/pfs-sbr-id/log/etn1.log')),
        etn2=('etn_pdu8_ipc_server .* --device=etn2', ('/home/hiro/src/pfs-sbr-id/etn_pdu8_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=etn2', '--log-file=/home/hiro/src/pfs-sbr-id/log/etn2.log')),
        etn3=('etn_pdu_ipc_server .* --device=etn3', ('/home/hiro/src/pfs-sbr-id/etn_pdu_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=etn3', '--log-file=/home/hiro/src/pfs-sbr-id/log/etn3.log')),
        smc1=('smc_hrz_ipc_server .* --device=smc1', ('/home/hiro/src/pfs-sbr-id/smc_hrz_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=smc1', '--log-file=/home/hiro/src/pfs-sbr-id/log/smc1.log')),
        smc2=('smc_hrz_ipc_server .* --device=smc2', ('/home/hiro/src/pfs-sbr-id/smc_hrz_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=smc2', '--log-file=/home/hiro/src/pfs-sbr-id/log/smc2.log')),
        htpb1=('edgetech_htpb_ipc_server .* --device=htpb1', ('/home/hiro/src/pfs-sbr-id/edgetech_htpb_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--device=htpb1', '--log-file=/home/hiro/src/pfs-sbr-id/log/htpb1.log', '--period=60')),
        tcs=('scr_tcs_ipc_server', ('/home/hiro/src/pfs-sbr-id/scr_tcs_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/tcs.log', '--period=60')),
        tcs1=('scr_tcs1_ipc_server', ('/home/hiro/src/pfs-sbr-id/scr_tcs1_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/tcs1.log')),
        rhc=('scr_rhc_ipc_server', ('/home/hiro/src/pfs-sbr-id/scr_rhc_ipc_server', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/rhc.log', '--period=60')),
        scrsupv=('scr_supervisor', ('/home/hiro/src/pfs-sbr-id/scr_supervisor', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/scr_supervisor.log')),
        spssupv=('sps_supervisor', ('/home/hiro/src/pfs-sbr-id/sps_supervisor', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/sps_supervisor.log')),
        spssupv2=('sps_supervisor_2', ('/home/hiro/src/pfs-sbr-id/sps_supervisor_2', '--config-file=/home/hiro/src/pfs-sbr-id/system_config.yml', '--log-file=/home/hiro/src/pfs-sbr-id/log/sps_supervisor_2.log')),
        enu1=('mhs_enu_ipc_logger .*--device=enu1', ('/home/hiro/src/pfs-sbr-id/mhs_enu_ipc_logger', '--device=enu1', '--log-file=/home/hiro/src/pfs-sbr-id/log/enu1.log', '--period=60')),
        enu2=('mhs_enu_ipc_logger .*--device=enu2', ('/home/hiro/src/pfs-sbr-id/mhs_enu_ipc_logger', '--device=enu2', '--log-file=/home/hiro/src/pfs-sbr-id/log/enu2.log', '--period=60')),
        enu3=('mhs_enu_ipc_logger .*--device=enu3', ('/home/hiro/src/pfs-sbr-id/mhs_enu_ipc_logger', '--device=enu3', '--log-file=/home/hiro/src/pfs-sbr-id/log/enu3.log', '--period=60')),
        enu4=('mhs_enu_ipc_logger .*--device=enu4', ('/home/hiro/src/pfs-sbr-id/mhs_enu_ipc_logger', '--device=enu4', '--log-file=/home/hiro/src/pfs-sbr-id/log/enu4.log', '--period=60'))
    )

    def __init__(self, period=5):

        self._period = period
        self._thread = None
        self._lock = threading.Lock()

    def start(self, key):

        try:
            subprocess.Popen(self.__class__._dict[key][1], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError:
            pass

    def stop(self, key):

        try:
            subprocess.run(('pkill', '-f', self.__class__._dict[key][0]))
        except OSError:
            pass

    def pid(self, key):

        try:
            return [int(x) for x in subprocess.run(('pgrep', '-f', self.__class__._dict[key][0]), stdout=subprocess.PIPE).stdout.split()]
        except OSError:
            pass
        return []

    def _background_task(self):

        while True:
            data = {x: len(self.pid(x)) > 0 for x in self.__class__._dict}
            timestamp = datetime.datetime.now().timestamp()
            socketio.emit('proc', {'timestamp': {'tv_sec': int(timestamp), 'tv_nsec': int(1e9 * (timestamp % 1))}, **data})
            socketio.sleep(self._period)

    def start_background_task(self):

        with self._lock:
            if self._thread is None:
                self._thread = socketio.start_background_task(target=self._background_task)
