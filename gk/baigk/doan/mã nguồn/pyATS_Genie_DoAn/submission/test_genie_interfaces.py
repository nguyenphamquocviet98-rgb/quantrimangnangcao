
from pyats import aetest
from pyats.topology import loader

EXPECTED = {
    "R1": {
        "FastEthernet0/0": "192.168.10.1",
        "FastEthernet0/1": "192.168.172.11",
        "Ethernet1/0": "10.0.12.1",
    },
    "R2": {
        "FastEthernet0/0": "192.168.172.12",
        "Ethernet1/0": "10.0.12.2",
        "Ethernet1/1": "10.0.23.1",
    },
    "R3": {
        "FastEthernet0/0": "192.168.30.1",
        "FastEthernet0/1": "192.168.172.13",
        "Ethernet1/0": "10.0.23.2",
    },
}


class Setup(aetest.CommonSetup):

    @aetest.subsection
    def connect_devices(self, testbed):
        for name in EXPECTED:
            testbed.devices[name].connect(log_stdout=False)


class GenieInterfaceTest(aetest.Testcase):

    @aetest.test
    def check_interfaces(self, testbed):
        errors = []

        for name, interfaces in EXPECTED.items():
            device = testbed.devices[name]

            data = device.parse("show ip interface brief")
            actual_interfaces = data.get("interface", {})

            for interface, expected_ip in interfaces.items():
                info = actual_interfaces.get(interface)

                if info is None:
                    errors.append(
                        f"{name}: Khong tim thay {interface}"
                    )
                    continue

                actual_ip = info.get("ip_address")
                status = info.get("status")
                protocol = info.get("protocol")

                if (
                    actual_ip == expected_ip
                    and status == "up"
                    and protocol == "up"
                ):
                    print(
                        f"[PASS] {name} {interface} "
                        f"{actual_ip} up/up"
                    )
                else:
                    error = (
                        f"{name} {interface}: "
                        f"IP={actual_ip}, "
                        f"Status={status}, "
                        f"Protocol={protocol}"
                    )
                    errors.append(error)
                    print(f"[FAIL] {error}")

        if errors:
            self.failed(
                "Phat hien loi interface:\n"
                + "\n".join(errors)
            )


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
