
from pyats import aetest
from pyats.topology import loader

EXPECTED_NEIGHBORS = {
    "R1": ["2.2.2.2"],
    "R2": ["1.1.1.1", "3.3.3.3"],
    "R3": ["2.2.2.2"]
}


class Setup(aetest.CommonSetup):

    @aetest.subsection
    def connect_devices(self, testbed):
        for name in EXPECTED_NEIGHBORS:
            testbed.devices[name].connect(log_stdout=False)


class OSPFTest(aetest.Testcase):

    @aetest.test
    def check_ospf_neighbors(self, testbed):
        for name, expected_ids in EXPECTED_NEIGHBORS.items():
            device = testbed.devices[name]
            output = device.execute("show ip ospf neighbor")

            neighbors = {}

            for line in output.splitlines():
                fields = line.split()
                if len(fields) >= 3 and fields[0] in expected_ids:
                    neighbors[fields[0]] = fields[2]

            for neighbor_id in expected_ids:
                state = neighbors.get(neighbor_id)

                if not state or not state.startswith("FULL"):
                    self.failed(
                        f"{name}: OSPF neighbor {neighbor_id} "
                        f"khong o trang thai FULL (state={state})"
                    )

                print(
                    f"[PASS] {name}: OSPF neighbor "
                    f"{neighbor_id} - {state}"
                )


class Cleanup(aetest.CommonCleanup):

    @aetest.subsection
    def disconnect_devices(self, testbed):
        for name in EXPECTED_NEIGHBORS:
            device = testbed.devices[name]
            if device.is_connected():
                device.disconnect()


if __name__ == "__main__":
    testbed = loader.load("testbed.yaml")
    aetest.main(testbed=testbed)
