
from pyats import aetest
from pyats.topology import loader

EXPECTED_ROUTES = {
    "R1": "192.168.30.0/24",
    "R3": "192.168.10.0/24"
}


class Setup(aetest.CommonSetup):

    @aetest.subsection
    def connect_devices(self, testbed):
        for name in EXPECTED_ROUTES:
            testbed.devices[name].connect(log_stdout=False)


class RoutingTest(aetest.Testcase):

    @aetest.test
    def check_ospf_routes(self, testbed):
        for name, network in EXPECTED_ROUTES.items():
            device = testbed.devices[name]

            output = device.execute("show ip route ospf")

            matching_lines = [
                line.strip()
                for line in output.splitlines()
                if line.strip().startswith("O")
                and network in line
            ]

            if not matching_lines:
                self.failed(
                    f"{name}: Khong tim thay OSPF route {network}"
                )

            print(f"[PASS] {name}: Da hoc OSPF route {network}")


class Cleanup(aetest.CommonCleanup):

    @aetest.subsection
    def disconnect_devices(self, testbed):
        for name in EXPECTED_ROUTES:
            device = testbed.devices[name]
            if device.is_connected():
                device.disconnect()


if __name__ == "__main__":
    testbed = loader.load("testbed.yaml")
    aetest.main(testbed=testbed)
