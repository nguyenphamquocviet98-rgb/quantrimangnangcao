
import re

from pyats import aetest
from pyats.topology import loader

PING_TARGETS = {
    "R1": "192.168.30.10",
    "R3": "192.168.10.10"
}


class Setup(aetest.CommonSetup):

    @aetest.subsection
    def connect_devices(self, testbed):
        for name in PING_TARGETS:
            testbed.devices[name].connect(log_stdout=False)


class PingTest(aetest.Testcase):

    @aetest.test
    def check_end_to_end(self, testbed):
        for name, target in PING_TARGETS.items():
            device = testbed.devices[name]

            output = device.execute(
                f"ping {target} repeat 5 timeout 2"
            )

            match = re.search(
                r"Success rate is (\d+) percent",
                output,
                re.IGNORECASE
            )

            if not match:
                self.failed(
                    f"{name}: Khong doc duoc ket qua ping. "
                    f"Output: {output}"
                )

            success_rate = int(match.group(1))

            if success_rate < 80:
                self.failed(
                    f"{name}: Ping {target} that bai "
                    f"({success_rate}%)"
                )

            print(
                f"[PASS] {name} ping {target}: "
                f"{success_rate}%"
            )


class Cleanup(aetest.CommonCleanup):

    @aetest.subsection
    def disconnect_devices(self, testbed):
        for name in PING_TARGETS:
            device = testbed.devices[name]
            if device.is_connected():
                device.disconnect()


if __name__ == "__main__":
    testbed = loader.load("testbed.yaml")
    aetest.main(testbed=testbed)
