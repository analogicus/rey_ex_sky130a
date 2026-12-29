def afterPlace(layout):
    # Close the guard ring with a tap cell below and above
    nmos = layout.makeCellGroup("nmos")
    stack = nmos.addStackByGroup("xo")
    stack.addTaps()


def beforeRoute(layout):
    # Ground: each source to its own guard ring
    layout.addGuardTie("VSS")

    # Gates
    layout.addConnectivityRoute("M1", "^IBPS_5U$", "||", "", 2, "", "")

    # Drains of the output transistors
    layout.addConnectivityRoute("M2", "^IBNS_20U$", "||", "", 2, "", "")
