
from pyats import aetest
from pyats.topology import loader

EXPECTED = {
    "R1": ("FastEthernet0/1", "192.168.172.11"),
    "R2": ("FastEthernet0/0", "192.168.172.12"),
    "R3": ("FastEthernet0/1", "192.168.172.13"),
}


class Setup(aetest.CommonSetup):

    @aetest.subsection
    def connect_devices(self, testbed):
        for name in EXPECTED:
            device = testbed.devices[name]
            device.connect(log_stdout=False)


class InterfaceTest(aetest.Testcase):

    @aetest.test
    def check_management_interfaces(self, testbed):
        for name, (interface, ip) in EXPECTED.items():
            device = testbed.devices[name]

            output = device.execute("show ip interface brief")

            matching_lines = [
                line for line in output.splitlines()
                if line.split() and line.split()[0] == interface
            ]

            if not matching_lines:
                self.failed(f"{name}: Khong tim thay {interface}")

            fields = matching_lines[0].split()

            if (
                len(fields) < 6
                or fields[1] != ip
                or fields[-2].lower() != "up"
                or fields[-1].lower() != "up"
            ):
                self.failed(
                    f"{name}: IP hoac trang thai interface khong dung: "
                    f"{matching_lines[0]}"
                )

            print(f"[PASS] {name}: {interface} - {ip} - up/up")


class Cleanup(aetest.CommonCleanup):

    @aetest.subsection
    def disconnect_devices(self, testbed):
        for name in EXPECTED:
            device = testbed.devices[name]
            if device.is_connected():
                device.disconnect()


if __name__ == "__main__":
    testbed = loader.load("testbed.yaml")
    aetest.main(testbed=testbed)

